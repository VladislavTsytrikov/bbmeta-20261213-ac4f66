import socket, ssl, time, os, urllib.request

def gw():
    try:
        for line in open('/proc/net/route').read().splitlines()[1:]:
            f = line.split()
            if f[1] == '00000000':
                h = f[2]
                return socket.inet_ntoa(bytes.fromhex(h)[::-1])
    except Exception:
        pass
    return 'unknown'

G = gw()
print('NET-GATEWAY', G, flush=True)
targets = [
    ('gw-kubelet', G, 10250), ('gw-kubelet-ro', G, 10255), ('gw-kubeproxy', G, 10256),
    ('gw-etcd', G, 2379), ('gw-etcd-peer', G, 2380), ('gw-docker', G, 2375),
    ('gw-containerd', G, 2376), ('gw-gateway', G, 80), ('gw-gateway-443', G, 443),
    ('gw-gateway-6443', G, 6443),
    ('k8s-api', '10.96.0.1', 443), ('k8s-api-alt', '10.96.0.1', 6443),
    ('coredns-metrics', '10.96.0.10', 9153),
    ('grafana', 'grafana.monitoring.svc.cluster.local', 3000),
    ('prometheus', 'prometheus.monitoring.svc.cluster.local', 9090),
    ('gitea', 'gitea.default.svc.cluster.local', 3000),
    ('gitlab', 'gitlab.default.svc.cluster.local', 80),
    ('kubernetes-dns', 'kubernetes.default.svc.cluster.local', 443),
    ('buildkit-pods', 'buildkit-pods.default.svc.cluster.local', 1234),
]
for name, host, port in targets:
    t = time.time()
    try:
        s = socket.create_connection((host, port), timeout=3)
        s.close()
        print('NET %s %s:%s OPEN %.2fs' % (name, host, port, time.time()-t), flush=True)
    except Exception as e:
        print('NET %s %s:%s ERR %s:%s %.2fs' % (name, host, port, type(e).__name__, str(e)[:60], time.time()-t), flush=True)

for name, host in [('gw-kubelet', G), ('k8s-api', '10.96.0.1')]:
    port = 10250 if 'kubelet' in name else 443
    url = 'https://%s:%d/pods' % (host, port) if port == 10250 else 'https://%s:%d/api' % (host, port)
    try:
        ctx = ssl._create_unverified_context()
        req = urllib.request.Request(url)
        r = urllib.request.urlopen(req, timeout=4, context=ctx)
        b = r.read(512)
        print('HTTP %s status=%s len=%d prefix=%r' % (name, r.status, len(b), b[:80]), flush=True)
    except Exception as e:
        print('HTTP %s error=%s:%s' % (name, type(e).__name__, str(e)[:100]), flush=True)
print('NETPROBE-DONE', flush=True)
