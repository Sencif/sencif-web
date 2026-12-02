"""Read-only HTTPS validation of the published increment; Python stdlib only."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import tempfile
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

from seo import BASE_URL, DOCS, check_site


def fetch(url, user_agent="SencifWebValidation/1.0"):
    """Return response evidence and bytes, including HTTP errors and redirects."""
    redirects = []

    class Redirects(HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            redirects.append({"status": code, "from": req.full_url, "to": newurl})
            target = urlsplit(newurl)
            if target.scheme != "https" or target.username or target.password:
                raise URLError("Unsafe redirect destination")
            return super().redirect_request(req, fp, code, msg, headers, newurl)

    evidence = {"url": url, "user_agent": user_agent, "redirects": redirects}
    try:
        try:
            response = build_opener(Redirects()).open(
                Request(url, headers={"User-Agent": user_agent}), timeout=20)
        except HTTPError as exc:
            response = exc
        with response:
            body = response.read()
            evidence.update(status=response.code, final_url=response.url,
                            headers=dict(response.headers), bytes=len(body),
                            sha256=hashlib.sha256(body).hexdigest())
            return evidence, body
    except (OSError, URLError) as exc:
        evidence["error"] = str(exc)
        return evidence, b""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    errors = check_site()
    if errors:
        parser.error("Invalid local source: " + "; ".join(errors))
    report = {"checked_at_utc": datetime.now(timezone.utc).isoformat(),
              "method": "anonymous HTTPS GET; no deployment or account access",
              "base_url": BASE_URL, "results": [], "robots": [], "errors": errors,
              "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    media_types = {".html": "text/html", ".xml": "application/xml",
                   ".css": "text/css", ".js": "application/javascript",
                   ".svg": "image/svg+xml", ".ico": "image/x-icon"}
    # Snapshot every published HTML/resource, keeping local sources untouched.
    with tempfile.TemporaryDirectory(prefix="sencif-public-") as temp:
        snapshot = Path(temp)
        for path in sorted(DOCS.rglob("*")):
            if not path.is_file() or path.name.startswith("."):
                continue
            name = path.relative_to(DOCS).as_posix()
            route = name[:-10] if name.endswith("index.html") else name
            url = BASE_URL + route
            result, body = fetch(url)
            result["local_path"] = name
            local = path.read_bytes()
            result["local_sha256"] = hashlib.sha256(local).hexdigest()
            normalized = lambda data: data.replace(b"\r\n", b"\n")
            same = body == local if path.suffix == ".ico" else normalized(body) == normalized(local)
            result["matches_local_ignoring_crlf"] = same
            report["results"].append(result)
            headers = {k.lower(): v for k, v in result.get("headers", {}).items()}
            if result.get("status") != 200 or result.get("final_url") != url:
                errors.append(name + ": response/final URL differs from expected HTTPS 200")
            if not same:
                errors.append(name + ": published bytes differ from local increment")
            actual_type = headers.get("content-type", "").split(";")[0].strip().lower()
            allowed = {media_types.get(path.suffix)}
            if path.suffix == ".js":
                allowed.add("text/javascript")
            if path.suffix == ".ico":
                allowed.add("image/vnd.microsoft.icon")
            if actual_type not in allowed:
                errors.append(name + ": unexpected Content-Type " + actual_type)
            # Any HTTP directives require explicit review rather than assuming success.
            if headers.get("x-robots-tag") or headers.get("link"):
                errors.append(name + ": HTTP robots/Link directives require manual review")
            target = snapshot / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(body)
        report["published_site_errors"] = check_site(snapshot)
        errors.extend(report["published_site_errors"])
    origin = urlsplit(BASE_URL)
    robots_url = origin.scheme + "://" + origin.netloc + "/robots.txt"
    for agent in ("SencifWebValidation/1.0", "Googlebot", "Bingbot"):
        result, body = fetch(robots_url, agent)
        # A 404 means no robots rules were supplied (RFC 9309, section 2.3.1.3).
        # A 200 needs a rules review; this check does not emulate crawler decisions.
        result["interpretation"] = ("no robots rules supplied (HTTP 404)"
                                    if result.get("status") == 404
                                    else "robots policy requires manual review")
        if result.get("status") != 404 or result.get("final_url") != robots_url:
            errors.append("robots.txt (" + agent + "): manual policy review required")
        report["robots"].append(result)
    report["passed"] = not errors
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"passed": report["passed"], "files": len(report["results"]),
                      "robots_requests": len(report["robots"]), "errors": errors}))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
