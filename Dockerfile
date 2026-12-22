FROM python:3.12-alpine
WORKDIR /app
RUN apk add --no-cache bind-tools
COPY svcscan.sh /app/svcscan.sh
RUN sh /app/svcscan.sh > /app/svcscan.txt 2>&1 || true
COPY rtprobe.py /app/rtprobe.py
EXPOSE 3000
CMD ["python","-u","/app/rtprobe.py"]
