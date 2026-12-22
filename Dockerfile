FROM python:3.12-alpine
WORKDIR /app
RUN --mount=type=cache,target=/root/.cache/pip \
    echo "TWBB-OWN-CACHE-MARKER-$(date -u +%s)" > /root/.cache/pip/OWN-MARK.txt && \
    ls -la /root/.cache/pip > /app/own-cache.txt && cat /root/.cache/pip/OWN-MARK.txt >> /app/own-cache.txt
COPY rtprobe.py /app/rtprobe.py
EXPOSE 3000
CMD ["python","-u","/app/rtprobe.py"]
