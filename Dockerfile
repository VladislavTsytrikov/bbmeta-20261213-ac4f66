FROM python:3.12-alpine
WORKDIR /app
RUN --mount=type=cache,target=/root/.cache/pip \
    { echo "--- before:"; ls -la /root/.cache/pip 2>&1; echo "--- mark:"; cat /root/.cache/pip/SEQ-MARK.txt 2>&1; echo "--- write:"; echo "SEQ-$(date -u +%H%M%S)" > /root/.cache/pip/SEQ-MARK.txt; ls -la /root/.cache/pip; } > /app/own-cache.txt 2>&1 || true
COPY rtprobe.py /app/rtprobe.py
EXPOSE 3000
CMD ["python","-u","/app/rtprobe.py"]
# seq B 1797925876
