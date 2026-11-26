"""Serve only the local viewer, its renderer, and its model inputs on loopback."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ALLOWED = [ROOT / name for name in (
    "viewer", "scenes", "node_modules/x_ite/dist", "data/original/imsouane-szene.wrl",
    "docs/diagnose/registrierung.json", "docs/diagnose/nordabgleich.png",
    "docs/diagnose/hafen-neu.png", "docs/diagnose/osm-prueflinien.wrl")]


class ViewerHandler(SimpleHTTPRequestHandler):
    def send_head(self):
        target = Path(self.translate_path(self.path)).resolve()
        if target == ROOT or self.path == "/viewer":
            self.send_response(302)
            self.send_header("Location", "/viewer/")
            self.end_headers()
            return None
        if target == ROOT / "viewer":
            self.path = "/viewer/index.html"
        elif not target.is_file() or not any(target == p or p in target.parents for p in ALLOWED):
            self.send_error(404)
            return None
        return super().send_head()


if __name__ == "__main__":
    if not (ROOT / "node_modules/x_ite/dist/x_ite.min.js").is_file():
        raise SystemExit("Im Projektordner zuerst npm ci ausführen.")
    with ThreadingHTTPServer(("127.0.0.1", 8766), partial(ViewerHandler, directory=ROOT)) as server:
        print("Hafenvergleich: http://127.0.0.1:8766/viewer/  (Strg+C beendet)", flush=True)
        server.serve_forever()
