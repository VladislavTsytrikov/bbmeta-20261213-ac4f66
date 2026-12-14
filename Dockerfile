FROM python:3.12-alpine
WORKDIR /app
COPY netprobe.py /app/netprobe.py
RUN python /app/netprobe.py > /app/net-probe.txt 2>&1 || true
CMD ["sh","-c","sleep 5; echo BUILD-NETPROBE; cat /app/net-probe.txt; sleep 3600"]
