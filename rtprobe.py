import os
print("TWOWN2", open('/app/own-cache.txt').read().replace('\n',' | '), flush=True)
import http.server, socketserver
class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.end_headers(); self.wfile.write(b"ok")
    def log_message(self,*a): pass
socketserver.TCPServer.allow_reuse_address=True
with socketserver.TCPServer(("0.0.0.0", int(os.environ.get("PORT","3000"))), H) as httpd:
    httpd.serve_forever()
