FROM python:3.12-alpine
WORKDIR /app
RUN --mount=type=cache,target=/root/.cache/pip \
    { echo "run=083920"; grep -o "pods/[0-9a-f-]*" /proc/self/mountinfo | head -1; echo "--- cache:"; ls -la /root/.cache/pip; echo "--- marker:"; cat /root/.cache/pip/TWBB-MARKER.txt 2>&1; } > /app/own.txt 2>&1 || true
COPY rtprobe.py /app/rtprobe.py
EXPOSE 3000
CMD ["python","-u","/app/rtprobe.py"]
