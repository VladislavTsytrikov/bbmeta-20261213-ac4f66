FROM python:3.12-slim
COPY rtprobe.py /rtprobe.py
CMD ["/bin/sh","-c","python3 /rtprobe.py > /out.txt 2>&1; while :; do cat /out.txt; sleep 300; done"]
