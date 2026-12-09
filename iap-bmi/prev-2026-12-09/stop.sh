#!/bin/sh
# Stop ONLY the process recorded in server.pid (and only if it is our server.py).
cd "$(dirname "$0")" || exit 1
[ -f server.pid ] || { echo "Not running (no server.pid)"; exit 0; }
PID=$(cat server.pid)
if tr '\0' ' ' < "/proc/$PID/cmdline" 2>/dev/null | grep -q "server.py"; then
  kill "$PID" && echo "Stopped pid $PID"
else
  echo "pid $PID is not our server (already stopped)"
fi
rm -f server.pid
