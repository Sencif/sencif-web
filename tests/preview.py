"""Serve docs/ locally at both / and /sencif-web/ for the browser regression."""

import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


class PreviewHandler(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        if path.startswith("/sencif-web/"):
            path = path[len("/sencif-web"):]
        return super().translate_path(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8768)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1] / "docs"
    handler = partial(PreviewHandler, directory=str(root))
    with ThreadingHTTPServer(("127.0.0.1", args.port), handler) as server:
        print("Preview: http://127.0.0.1:{0}/ and /sencif-web/".format(args.port), flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
