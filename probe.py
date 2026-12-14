import urllib.request, hashlib, ssl, os
ctx = ssl._create_unverified_context()
R = []
def q(name, url, headers=None, method="GET", show=False):
    try:
        req = urllib.request.Request(url, headers=headers or {}, method=method)
        r = urllib.request.urlopen(req, timeout=5, context=ctx)
        b = r.read(4096)
        if show:
            extra = "value=" + repr(b[:60].decode("utf-8", "replace"))
        else:
            extra = "len=%d sha8=%s" % (len(b), hashlib.sha256(b).hexdigest()[:8])
        R.append("%s:OK(%s,%s)" % (name, r.status, extra))
        return b
    except Exception as e:
        R.append("%s:ERR(%s:%s)" % (name, type(e).__name__, str(e)[:70]))
        return None
q("AWS-LIST", "http://169.254.169.254/latest/meta-data/")
q("AWS-IID", "http://169.254.169.254/latest/meta-data/instance-id", show=True)
q("AWS-TOKEN", "http://169.254.169.254/latest/api/token", {"X-aws-ec2-metadata-token-ttl-seconds": "60"}, method="PUT")
role = q("AWS-ROLE", "http://169.254.169.254/latest/meta-data/iam/security-credentials/", show=True)
if role:
    rn = role.decode("utf-8", "replace").strip().splitlines()[0].strip()
    if rn:
        q("AWS-CRED", "http://169.254.169.254/latest/meta-data/iam/security-credentials/" + rn)
q("GCP-ID", "http://metadata.google.internal/computeMetadata/v1/instance/id", {"Metadata-Flavor": "Google"}, show=True)
q("GCP-TOK", "http://metadata.google.internal/computeMetadata/v1/instance/service-accounts/default/token", {"Metadata-Flavor": "Google"})
q("OS-META", "http://169.254.169.254/openstack/latest/meta_data.json")
q("K8S-API", "https://kubernetes.default.svc/api")
q("ECS-CRED", "http://169.254.170.2/v2/credentials")
sa = "/var/run/secrets/kubernetes.io/serviceaccount/token"
R.append("K8S-SA:%s" % ("present len=%d" % os.path.getsize(sa) if os.path.exists(sa) else "absent"))
print("PROBE-RESULT " + " | ".join(R), flush=True)
