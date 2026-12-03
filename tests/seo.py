"""Validate the static public site and maintain its sitemap (Python 3 stdlib only)."""

import argparse
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urljoin, urlsplit
import xml.etree.ElementTree as ET

BASE_URL = "https://sencif.github.io/sencif-web/"
DOCS = Path(__file__).resolve().parents[1] / "docs"
NS = "http://www.sitemaps.org/schemas/sitemap/0.9"


class PageParser(HTMLParser):
    """Collect actual HTML elements; do not execute scripts or fetch remote links."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags = []
        self.titles = []
        self.headings = []
        self.text = []
        self._capture = None

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))
        if tag == "title" or re.fullmatch(r"h[1-6]", tag):
            self._capture = (tag, [])

    def handle_endtag(self, tag):
        if self._capture and self._capture[0] == tag:
            text = " ".join("".join(self._capture[1]).split())
            (self.titles if tag == "title" else self.headings).append((tag, text))
            self._capture = None

    def handle_data(self, data):
        self.text.append(data)
        if self._capture:
            self._capture[1].append(data)


def load_pages(root):
    """Discover content pages, validating root Google verification files separately."""
    pages = {}
    for path in sorted(root.rglob("*.html")):
        if path.parent == root and re.fullmatch(r"google[0-9a-f]+\.html", path.name):
            expected = ("google-site-verification: " + path.name).encode("ascii")
            if path.read_bytes().rstrip(b"\r\n") != expected:
                raise ValueError(path.name + ": archivo de verificacion Google con contenido incorrecto")
            continue
        parser = PageParser()
        parser.feed(path.read_text(encoding="utf-8-sig"))
        pages[path.relative_to(root).as_posix()] = parser
    return pages


def _route(name):
    return name[:-10] if name.endswith("index.html") else name


def _values(page, tag, **attrs):
    return [a for t, a in page.tags if t == tag and all(a.get(k) == v for k, v in attrs.items())]


def _local_path(url, base_url):
    target, base = urlsplit(url), urlsplit(base_url)
    if target.scheme != base.scheme or target.netloc != base.netloc:
        return None
    if not target.path.startswith(base.path):
        raise ValueError("destino fuera del prefijo publico: " + url)
    path = unquote(target.path[len(base.path):])
    return path + "index.html" if not path or path.endswith("/") else path


def check_site(root=DOCS, base_url=BASE_URL, check_sitemap=True):
    """Return all source and sitemap inconsistencies; never mutate the site."""
    root = Path(root).resolve()
    base = urlsplit(base_url)
    errors = []
    if (base.scheme != "https" or not base.netloc or not base.path.endswith("/")
            or base.query or base.fragment or base.username or base.password):
        return ["La base publica debe ser HTTPS, sin credenciales/query/fragmento y terminar en /. "]
    try:
        pages = load_pages(root)
    except (OSError, UnicodeError, ValueError) as exc:
        return [str(exc)]
    if not pages or "index.html" not in pages:
        return ["Falta la portada HTML publica"]
    expected = {base_url + _route(name): name for name in pages}
    graph = {name: set() for name in pages}
    titles, descriptions = [], []

    def fail(name, message):
        errors.append(name + ": " + message)

    for name, page in pages.items():
        canonical_url = base_url + _route(name)
        language = "es" if name.startswith("es/") else "en"
        if any(marker in "".join(page.text) for marker in ("\u00c2\u00b7", "\u00e2\u2020", "\ufffd")):
            fail(name, "texto con caracteres de codificacion deteriorados")
        html = _values(page, "html")
        if len(html) != 1 or html[0].get("lang") != language:
            fail(name, "lang no corresponde al idioma de la ruta")
        if len(page.titles) != 1 or not page.titles[0][1].strip():
            fail(name, "debe tener un titulo no vacio")
        else:
            titles.append(page.titles[0][1])
        desc = _values(page, "meta", name="description")
        if len(desc) != 1 or not desc[0].get("content", "").strip():
            fail(name, "debe tener una descripcion no vacia")
        else:
            descriptions.append(desc[0]["content"])
        if len([h for h, text in page.headings if h == "h1" and text]) != 1:
            fail(name, "debe tener un h1 descriptivo")
        previous = 0
        for heading, text in page.headings:
            level = int(heading[1])
            if level > previous + 1 or not text:
                fail(name, "jerarquia de encabezados incoherente: " + heading)
            previous = level
        ids = [a["id"] for _, a in page.tags if "id" in a]
        if len(ids) != len(set(ids)):
            fail(name, "identificadores HTML duplicados")
        canonicals = _values(page, "link", rel="canonical")
        if len(canonicals) != 1 or canonicals[0].get("href") != canonical_url:
            fail(name, "canonica distinta de la URL propia confirmada")
        alternates = _values(page, "link", rel="alternate")
        alternates = [a for a in alternates if "hreflang" in a]
        alts = {a["hreflang"]: a.get("href") for a in alternates}
        if len(alternates) != 3 or set(alts) != {"en", "es", "x-default"}:
            fail(name, "alternas: se requieren en, es y x-default sin duplicados")
        if alts.get(language) != canonical_url or alts.get("x-default") != alts.get("en"):
            fail(name, "alternas propia o x-default incoherentes")
        for lang in ("en", "es"):
            target = expected.get(alts.get(lang))
            if not target:
                fail(name, "alterna inexistente: " + lang)
                continue
            other = pages[target]
            if not _values(other, "html", lang=lang):
                fail(name, "idioma de alterna incorrecto: " + lang)
            reciprocal = {a.get("hreflang"): a.get("href")
                          for a in _values(other, "link", rel="alternate")}
            if any(reciprocal.get(k) != alts.get(k) for k in ("en", "es", "x-default")):
                fail(name, "alternas no reciprocas: " + lang)
        for tag, attrs in page.tags:
            if tag == "meta" and attrs.get("name", "").lower() in ("robots", "googlebot", "bingbot"):
                tokens = re.split(r"[,\s]+", attrs.get("content", "").lower())
                if {"noindex", "nofollow", "none"}.intersection(tokens):
                    fail(name, "restriccion de indexacion/rastreo en meta")
            if tag == "base" or (tag == "meta" and attrs.get("http-equiv", "").lower() in ("refresh", "x-robots-tag")):
                fail(name, "base o redireccion/restriccion HTML requiere revision")
            ref = attrs.get("href") if tag in ("a", "link", "use") else attrs.get("src")
            if ref is None:
                continue
            url = urljoin(canonical_url, ref)
            try:
                local = _local_path(url, base_url)
            except ValueError as exc:
                fail(name, str(exc))
                continue
            if local is None:
                continue
            path = (root / local).resolve()
            if not path.is_relative_to(root) or not path.is_file():
                fail(name, "enlace/recurso inexistente: " + ref)
                continue
            fragment = unquote(urlsplit(url).fragment)
            if local in pages:
                if tag == "a":
                    graph[name].add(local)
                if fragment and fragment not in {a.get("id") for _, a in pages[local].tags}:
                    fail(name, "fragmento inexistente: " + ref)
    for kind, values in (("titulos", titles), ("descripciones", descriptions)):
        for value, count in Counter(values).items():
            if count > 1:
                errors.append(kind + " duplicados: " + value)
    reached, pending = set(), ["index.html"]
    while pending:
        name = pending.pop()
        if name not in reached:
            reached.add(name)
            pending.extend(graph[name] - reached)
    for name in sorted(pages.keys() - reached):
        fail(name, "pagina no alcanzable mediante enlaces HTML desde la portada")
    if check_sitemap:
        try:
            sitemap = ET.parse(root / "sitemap.xml").getroot()
            if sitemap.tag != "{" + NS + "}urlset":
                errors.append("sitemap: raiz o namespace incorrectos")
            entries = sitemap.findall("{" + NS + "}url")
            locations = [u.findtext("{" + NS + "}loc") for u in entries]
            if len(locations) != len(set(locations)):
                errors.append("sitemap: URLs duplicadas")
            if set(locations) != set(expected):
                errors.append("sitemap: no coincide con el conjunto de canonicas publicas")
            if len(entries) != len(list(sitemap)) or any(len(u.findall("{" + NS + "}loc")) != 1 for u in entries):
                errors.append("sitemap: estructura de entradas incorrecta")
        except (OSError, ET.ParseError) as exc:
            errors.append("sitemap: " + str(exc))
    return errors


def write_sitemap(root=DOCS, base_url=BASE_URL):
    """Write canonical URLs only after source validation; return errors if invalid."""
    errors = check_site(root, base_url, check_sitemap=False)
    if errors:
        return errors
    ET.register_namespace("", NS)
    sitemap = ET.Element("{" + NS + "}urlset")
    for name in load_pages(Path(root)):
        entry = ET.SubElement(sitemap, "{" + NS + "}url")
        ET.SubElement(entry, "{" + NS + "}loc").text = base_url + _route(name)
    ET.indent(sitemap, space="  ")
    ET.ElementTree(sitemap).write(Path(root) / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    return []


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--docs", type=Path, default=DOCS)
    parser.add_argument("--base-url", default=BASE_URL, help="Confirmed HTTPS public base, ending in /")
    parser.add_argument("--write-sitemap", action="store_true", help="Validate HTML, then regenerate sitemap.xml")
    args = parser.parse_args()
    errors = (write_sitemap(args.docs, args.base_url) if args.write_sitemap
              else check_site(args.docs, args.base_url))
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        return 1
    print("SEO OK: {} paginas; {}".format(len(load_pages(args.docs)),
          "sitemap regenerado" if args.write_sitemap else "metadatos, enlaces, idiomas, canonicas y sitemap coherentes"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
