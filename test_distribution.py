"""Independent static-host smoke test; synthetic fixtures only."""
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from threading import Thread
from urllib.request import urlopen
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *_):
        pass
with ThreadingHTTPServer(("127.0.0.1", 0), partial(Quiet, directory="dist")) as server:
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    base = f"http://127.0.0.1:{server.server_port}"
    paths = [(("/" if p.name == "index.html" and p.parent.name == "dist" else
                "/en/" if p.name == "index.html" else "/" + str(p.relative_to("dist"))), p)
             for p in sorted(Path("dist").rglob("*")) if p.is_file()]
    try:
        for path, file in paths:
            with urlopen(base + path, timeout=5) as response:
                assert response.status == 200 and response.read() == file.read_bytes(), path
        assert len(paths) == 38, len(paths)
    finally:
        server.shutdown()
        thread.join()
print("PASS: 38 static files served and matched expected bytes.")
