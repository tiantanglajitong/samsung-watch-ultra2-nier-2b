#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
if [ "$#" -ne 1 ]; then
  echo '用法: ./tools/install.sh 手表IP:连接端口（请先 adb pair）' >&2
  exit 2
fi
adb connect "$1"
adb -s "$1" install -r dist/YoRHa_Expedition_Weather_1.3.1_debug.apk
