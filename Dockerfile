FROM python:3.12-alpine
WORKDIR /app
# the daemon itself fetches this: internal Directus seen from the builder pod network
ADD http://192.168.3.152/server/health /app/internal-health.txt
COPY rtprobe.py /app/rtprobe.py
EXPOSE 3000
CMD ["python","-u","/app/rtprobe.py"]
