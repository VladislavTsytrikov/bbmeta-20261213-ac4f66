FROM python:3.12-alpine
WORKDIR /app
RUN --mount=type=cache,target=/root/.cache/pip \
    { echo "run=075601"; echo "--- before:"; ls -la /root/.cache/pip 2>&1; echo "--- mark:"; cat /root/.cache/pip/SEQ-MARK.txt 2>&1; } > /app/own-cache.txt 2>&1 || true
COPY rtprobe.py /app/rtprobe.py
EXPOSE 3000
CMD ["python","-u","/app/rtprobe.py"]
