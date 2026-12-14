FROM python:3.12-alpine
WORKDIR /app
COPY probe.py /app/probe.py
RUN python /app/probe.py > /app/build-probe.txt 2>&1 || true
CMD ["sh","-c","sleep 5; echo BUILD-PROBE; cat /app/build-probe.txt; echo RUNTIME-PROBE; python /app/probe.py; exec python3 -m http.server 8080"]
