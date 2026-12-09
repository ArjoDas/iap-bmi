#!/bin/sh
# Start the IAP BMI web page. Self-contained: uses only files in this folder,
# runs as the current user, no sudo, no system services.
#   sh start.sh [port]            (default 8090)
#   BIND_WAIT=15 sh start.sh      (keep retrying a busy port for 15 s)
cd "$(dirname "$0")" || exit 1
PORT="${1:-8090}"
if [ -f server.pid ] && kill -0 "$(cat server.pid)" 2>/dev/null; then
  echo "Already running (pid $(cat server.pid))"; exit 0
fi
nohup setsid nice -n 10 python3 serve.py "$PORT" "${BIND_WAIT:-0}" > server.log 2>&1 < /dev/null &
echo $! > server.pid
echo "Started on port $PORT (pid $(cat server.pid))"
