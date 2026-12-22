FROM python:3.12-alpine
WORKDIR /app
RUN --mount=type=cache,target=/root/.cache/pip \
    { echo "run=093010"; grep -o "pods/[0-9a-f-]*" /proc/self/mountinfo | head -1; echo "PLATFORM-WROTE-093010" > /root/.cache/pip/PLATFORM-SEED.txt; ls -la /root/.cache/pip; } > /app/own.txt 2>&1 || true
COPY rtprobe.py /app/rtprobe.py
EXPOSE 3000
CMD ["python","-u","/app/rtprobe.py"]
