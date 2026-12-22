FROM python:3.12-alpine
WORKDIR /app
RUN --mount=type=cache,target=/root/.cache/pip \
    { echo "run=080400"; ls -la /root/.cache/pip 2>&1; echo "--- seq:"; cat /root/.cache/pip/SEQ-MARK.txt 2>&1; echo "--- twbb:"; cat /root/.cache/pip/TWBB-MARKER.txt 2>&1; } > /app/own-cache.txt 2>&1 || true
COPY rtprobe.py /app/rtprobe.py
EXPOSE 3000
CMD ["python","-u","/app/rtprobe.py"]
