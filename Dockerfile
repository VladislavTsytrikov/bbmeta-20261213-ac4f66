FROM python:3.12-alpine
WORKDIR /app
RUN apk add --no-cache iproute2 >/dev/null 2>&1 || true
COPY rtprobe.py /app/rtprobe.py
EXPOSE 3000
CMD ["python","-u","/app/rtprobe.py"]
