#!/bin/sh
# Stop the server and delete this folder. Nothing else on the system is touched.
DIR="$(cd "$(dirname "$0")" && pwd)"
sh "$DIR/stop.sh"
case "$DIR" in */iap-bmi) rm -rf "$DIR" && echo "Removed $DIR";; *) echo "Refusing: unexpected folder $DIR";; esac
