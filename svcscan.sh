#!/bin/sh
echo "SVCSCAN-START $(date -u +%H:%M:%S)"
echo "RESOLV: $(tr '\n' ' ' < /etc/resolv.conf)"
echo "HOSTNAME: $(hostname)"
for net in 10.96.0 10.96.1; do
  for i in $(seq 1 254); do
    out=$(dig +short +time=1 +tries=1 -x $net.$i 2>/dev/null)
    [ -n "$out" ] && echo "SVC $net.$i $out"
    sleep 0.05
  done
  echo "SVCSCAN-NET-DONE $net"
done
for n in registry docker-registry harbor nexus distribution image-registry apps-api controller builder deployer agent apps api; do
  for ns in default kube-system registry harbor platform apps twc; do
    out=$(dig +short +time=1 +tries=1 $n.$ns.svc.cluster.local 2>/dev/null)
    [ -n "$out" ] && echo "NAME $n.$ns $out"
  done
done
echo "SVCSCAN-DONE $(date -u +%H:%M:%S)"
