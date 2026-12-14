FROM python:3.12-alpine
COPY probe.py /probe.py
RUN python /probe.py
CMD ["sh","-c","python /probe.py; python3 -m http.server 8080"]
