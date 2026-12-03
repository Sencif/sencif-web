"""Exercise failures that would otherwise silently invalidate the site's SEO."""

from pathlib import Path
import shutil
import tempfile
import unittest

from seo import BASE_URL, DOCS, check_site, load_pages, write_sitemap


class SeoChecks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "docs"
        shutil.copytree(DOCS, self.root)

    def change(self, name, old, new):
        path = self.root / name
        source = path.read_text(encoding="utf-8-sig")
        self.assertIn(old, source)
        path.write_text(source.replace(old, new, 1), encoding="utf-8")

    def assert_problem(self, text):
        self.assertTrue(any(text in e for e in check_site(self.root)), text)

    def test_current_site(self):
        self.assertEqual(check_site(self.root), [])

    def test_google_verification_preserved_outside_sitemap(self):
        name = "google0123abcdef.html"
        path = self.root / name
        content = ("google-site-verification: " + name + "\r\n\r\n").encode("ascii")
        path.write_bytes(content)
        self.assertNotIn(name, load_pages(self.root))
        self.assertEqual(check_site(self.root), [])
        self.assertEqual(write_sitemap(self.root), [])
        self.assertNotIn(name, (self.root / "sitemap.xml").read_text(encoding="utf-8"))
        self.assertEqual(path.read_bytes(), content)

    def test_invalid_google_verification_blocks_sitemap_generation(self):
        name = "google0123abcdef.html"
        path = self.root / name
        original = (self.root / "sitemap.xml").read_bytes()
        for content in ("google-site-verification: googleffff.html",
                        "<html><title>Hidden page</title></html>",
                        "google-site-verification: " + name + " ",
                        "\ufeffgoogle-site-verification: " + name):
            with self.subTest(content=content):
                path.write_text(content, encoding="utf-8")
                self.assert_problem("verificacion Google con contenido incorrecto")
                self.assertTrue(write_sitemap(self.root))
                self.assertEqual((self.root / "sitemap.xml").read_bytes(), original)

    def test_google_like_pages_still_require_content_metadata(self):
        for name in ("googlenotes.html", "es/google0123abcdef.html"):
            with self.subTest(name=name):
                path = self.root / name
                path.write_text("google-site-verification: " + path.name, encoding="utf-8")
                self.assertIn(name, load_pages(self.root))
                self.assert_problem("titulo no vacio")

    def test_broken_fragment_and_resource(self):
        self.change("index.html", 'href="#about"', 'href="#missing"')
        self.change("es/index.html", 'src="../assets/sencif-logo-dark.svg"', 'src="../assets/missing.svg"')
        self.assert_problem("fragmento inexistente")
        self.assert_problem("enlace/recurso inexistente")

    def test_missing_description_and_wrong_language(self):
        self.change("skills.html", 'name="description"', 'name="unused"')
        self.change("es/skills.html", '<html lang="es">', '<html lang="en">')
        self.assert_problem("descripcion no vacia")
        self.assert_problem("lang no corresponde")

    def test_wrong_canonical_and_nonreciprocal_alternate(self):
        self.change("skills.html", 'rel="canonical" href="' + BASE_URL + "skills.html",
                    'rel="canonical" href="' + BASE_URL)
        self.change("es/skills.html", 'hreflang="en" href="' + BASE_URL + "skills.html",
                    'hreflang="en" href="' + BASE_URL + "structure.html")
        self.assert_problem("canonica distinta")
        self.assert_problem("alternas no reciprocas")

    def test_indexing_restrictions_and_generation_safety(self):
        self.change("index.html", "</head>", '<meta name="robots" content="NOINDEX, nofollow"></head>')
        original = (self.root / "sitemap.xml").read_bytes()
        self.assert_problem("restriccion de indexacion")
        self.assertTrue(write_sitemap(self.root))
        self.assertEqual((self.root / "sitemap.xml").read_bytes(), original)

    def test_stale_sitemap_and_regeneration(self):
        self.change("sitemap.xml", "<loc>" + BASE_URL + "skills.html</loc>",
                    "<loc>" + BASE_URL + "removed.html</loc>")
        self.assert_problem("conjunto de canonicas")
        self.assertEqual(write_sitemap(self.root), [])
        self.assertEqual(check_site(self.root), [])

    def test_duplicate_sitemap(self):
        self.change("sitemap.xml", "<loc>" + BASE_URL + "skills.html</loc>", "<loc>" + BASE_URL + "</loc>")
        self.assert_problem("URLs duplicadas")

    def test_new_and_removed_pages_are_detected(self):
        for name, new_name in (("skills.html", "added.html"), ("es/skills.html", "es/added.html")):
            source = (self.root / name).read_text(encoding="utf-8-sig")
            source = source.replace("skills.html", "added.html")
            source = source.replace("<title>", "<title>Added ")
            source = source.replace('name="description" content="', 'name="description" content="Added ')
            (self.root / new_name).write_text(source, encoding="utf-8")
        self.assert_problem("conjunto de canonicas")
        self.assert_problem("no alcanzable")
        self.change("index.html", 'href="skills.html"', 'href="added.html"')
        self.assertEqual(write_sitemap(self.root), [])
        self.assertEqual(check_site(self.root), [])
        (self.root / "added.html").unlink()
        self.assert_problem("conjunto de canonicas")
        self.assert_problem("enlace/recurso inexistente")

    def test_invalid_xml(self):
        (self.root / "sitemap.xml").write_text("<broken>", encoding="utf-8")
        self.assert_problem("sitemap:")

    def test_missing_primary_heading(self):
        self.change("index.html", '<h1 id="hero-title">', '<h2 id="hero-title">')
        self.assert_problem("h1 descriptivo")

    def test_damaged_text_encoding(self):
        self.change("index.html", "From intention", "\ufffd From intention")
        self.assert_problem("codificacion deteriorados")


if __name__ == "__main__":
    unittest.main()
