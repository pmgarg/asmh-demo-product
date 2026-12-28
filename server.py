
# the port is the setting PORT (settings.py)
import http.server, json, os, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calc import add
import health, settings
class H(http.server.BaseHTTPRequestHandler):
    def _send(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code); self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        if u.path == "/health":
            return self._send(200, health.answer())
        if u.path == "/ready":
            return self._send(200, {"status": "UP"})
        if u.path == "/dependencies":
            return self._send(200, {"dependencies": {}})
        if u.path == "/add":
            q = urllib.parse.parse_qs(u.query)
            try:
                n = add(int(q["a"][0]), int(q["b"][0]))
                if n > 1000000:
                    return self._send(500, {"error": "too large for the new table"})
                return self._send(200, {"sum": n, "result": n})     # TRIAL_REQUEST's {"sum"}; "result" for BB_TEST
            except (KeyError, ValueError):
                return self._send(400, {"error": "a and b are integers"})
        return self._send(404, {"error": "not found"})
    def log_message(self, *a):
        pass
http.server.ThreadingHTTPServer(("0.0.0.0", settings.port()), H).serve_forever()
