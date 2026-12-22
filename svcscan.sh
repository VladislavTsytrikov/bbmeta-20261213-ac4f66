#!/bin/sh
echo "SVCSCAN-START $(date -u +%H:%M:%S)"
echo "RESOLV: $(tr '\n' ' ' < /etc/resolv.conf)"
# PTR sweep over the cluster service range: CoreDNS answers with service names
for net in 10.96.0 10.96.1 10.96.2; do
  for i in $(seq 1 254); do
    out=$(dig +short +time=1 +tries=1 -x $net.$i 2>/dev/null)
    [ -n "$out" ] && echo "SVC $net.$i $out"
    sleep 0.18
  done
  echo "SVCSCAN-NET-DONE $net"
done
# conventional names
for n in registry docker-registry harbor nexus distribution image-registry apps-api controller builder deployer agent; do
  for ns in default kube-system registry harbor platform apps; do
    out=$(dig +short +time=1 +tries=1 $n.$ns.svc.cluster.local 2>/dev/null)
    [ -n "$out" ] && echo "NAME $n.$ns $out"
    sleep 0.1
  done
done
echo "SVCSCAN-DONE $(date -u +%H:%M:%S)"
