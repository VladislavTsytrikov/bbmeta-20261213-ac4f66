import os
M = "TWRT6"
for path, tag in [("/app/internal-health.txt", "INTERNAL")]:
    try:
        with open(path, 'rb') as f:
            data = f.read(2000)
        print(M, tag, "len=%d" % len(data), repr(data[:800]), flush=True)
    except Exception as e:
        print(M, tag, "ERR", e, flush=True)
print(M, "DONE6", flush=True)
import http.server, socketserver
class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.end_headers(); self.wfile.write(b"ok")
    def log_message(self, *a): pass
socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("0.0.0.0", int(os.environ.get("PORT","3000"))), H) as httpd:
    httpd.serve_forever()
