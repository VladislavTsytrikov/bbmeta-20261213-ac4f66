import os
M = "TWRT4"
def dump(path, tag):
    try:
        with open(path) as f:
            for line in f:
                line = line.strip()
                if line:
                    print(M, tag, line, flush=True)
    except Exception as e:
        print(M, tag, "ERR", e, flush=True)

dump("/app/add-control.txt", "ADDCTL")
dump("/app/svcscan.txt", "SCAN")
print(M, "DONE4", flush=True)

import http.server, socketserver
class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.end_headers(); self.wfile.write(b"ok")
    def log_message(self, *a): pass
socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("0.0.0.0", int(os.environ.get("PORT","3000"))), H) as httpd:
    httpd.serve_forever()
