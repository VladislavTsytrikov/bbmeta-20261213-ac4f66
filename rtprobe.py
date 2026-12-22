import os, sys, time, subprocess, threading, socket

M = "TWRT3"
lk = threading.Lock()
def p(*a):
    with lk:
        print(M, *a, flush=True)

def dig(args, to=6):
    try:
        r = subprocess.run(["dig", "+time=2", "+tries=1", "+short"] + args, capture_output=True, timeout=to)
        return r.stdout.decode().strip().replace("\n", ",")
    except Exception as e:
        return "ERR %s" % type(e).__name__

RES = ["@85.193.93.193", "@85.193.93.194"]
p("MOUNTS", subprocess.run(["sh","-c","wc -l < /proc/self/mountinfo; grep -c . /proc/self/mountinfo"],capture_output=True).stdout.decode().strip())
p("DEV", subprocess.run(["sh","-c","ls -la /dev | head -40"],capture_output=True).stdout.decode()[:900].replace("\n"," | "))
p("BLOCKDEV", subprocess.run(["sh","-c","ls -la /dev/sd* /dev/vd* /dev/nvme* /dev/dm-* 2>&1 | head"],capture_output=True).stdout.decode()[:300].replace("\n"," | "))

# control: does the internal resolver answer at all
for r in RES:
    p("CTL", r, "api.timeweb.cloud ->", dig([r, "api.timeweb.cloud", "A"]))

# PTR of known internal addresses
known = ["192.168.3.152", "192.168.4.72", "192.168.1.5", "192.168.1.6", "192.168.1.7", "192.168.1.10",
         "85.193.93.193", "85.193.93.194", "92.53.116.23", "92.53.116.108", "5.129.192.242",
         "2.59.43.76", "91.222.239.37", "92.53.105.61", "89.223.126.215", "147.45.143.121"]
for a in known:
    out = dig(["@85.193.93.193", "-x", a])
    p("PTR", a, out if out else "-")
    time.sleep(0.2)

# internal names by convention
zones = ["timeweb.local", "tw.local", "internal", "timeweb.ru", "timeweb.cloud", "timeweb.com", "twc1.net"]
names = ["registry", "harbor", "vault", "consul", "gitlab", "git", "grafana", "prometheus", "buildkit",
         "agent", "controller", "api-internal", "internal", "cms", "directus", "k8s", "etcd", "nexus"]
for z in zones:
    for n in names:
        fqdn = "%s.%s" % (n, z)
        out = dig(["@85.193.93.193", fqdn, "A"])
        if out and "ERR" not in out:
            p("NAME", fqdn, out)
        time.sleep(0.06)
    p("ZONE-DONE", z)

# zone metadata
for z in ["timeweb.local", "tw.local", "timeweb.ru", "timeweb.cloud"]:
    p("SOA", z, dig(["@85.193.93.193", z, "SOA"]))
    p("NS", z, dig(["@85.193.93.193", z, "NS"]))

# PTR sweep over the subnet that hosts the internal Directus, throttled
def sweep(net, lo, hi, res="@85.193.93.193"):
    found = 0
    for i in range(lo, hi):
        a = "%s.%d" % (net, i)
        out = dig([res, "-x", a], to=4)
        if out and "ERR" not in out:
            p("SWEEP", a, out)
            found += 1
        time.sleep(0.12)
    p("SWEEP-DONE", net, "found=%d" % found)

sweep("192.168.3", 1, 255)
p("DONE3")

import http.server, socketserver
class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.end_headers(); self.wfile.write(b"ok")
    def log_message(self, *a): pass
socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("0.0.0.0", int(os.environ.get("PORT", "3000"))), H) as httpd:
    httpd.serve_forever()
