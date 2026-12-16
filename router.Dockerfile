
FROM alpine:3.20

RUN apk add --no-cache python3 py3-flask iproute2

WORKDIR /app

COPY router.py .

EXPOSE 8000

CMD ["sh", "-c", "tc qdisc replace dev eth0 root netem delay 40ms && tc qdisc replace dev eth1 root netem delay 40ms && python3 router.py"]
