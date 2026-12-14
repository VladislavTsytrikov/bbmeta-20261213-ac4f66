import urllib.request, hashlib, ssl
ctx = ssl._create_unverified_context()
def q(name, url, headers=None, method="GET", show=False):
    try:
        req = urllib.request.Request(url, headers=headers or {}, method=method)
        r = urllib.request.urlopen(req, timeout=5, context=ctx)
        b = r.read(4096)
        extra = f" value={b[:80]!r}" if show else f" len={len(b)} sha8={hashlib.sha256(b).hexdigest()[:8]}"
        print(f"PROBE {name} status={r.status}{extra}", flush=True)
    except Exception as e:
        print(f"PROBE {name} error={type(e).__name__}: {e}", flush=True)
q("AWS-LIST", "http://169.254.169.254/latest/meta-data/")
q("AWS-IID", "http://169.254.169.254/latest/meta-data/instance-id", show=True)
q("AWS-TOKEN", "http://169.254.169.254/latest/api/token", {"X-aws-ec2-metadata-token-ttl-seconds": "60"}, method="PUT")
q("GCP-ID", "http://metadata.google.internal/computeMetadata/v1/instance/id", {"Metadata-Flavor": "Google"}, show=True)
q("OS-META", "http://169.254.169.254/openstack/latest/meta_data.json")
q("K8S-API", "https://kubernetes.default.svc/api")
q("ECS-CRED", "http://169.254.170.2/v2/credentials")
print("PROBE DONE", flush=True)
