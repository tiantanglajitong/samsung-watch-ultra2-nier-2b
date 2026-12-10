#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p signing validation
python3 tools/generate_watchface.py
if [ ! -f signing/local-debug.keystore ]; then
  keytool -genkeypair -keystore signing/local-debug.keystore \
    -storepass android -keypass android -alias androiddebugkey \
    -keyalg RSA -keysize 2048 -validity 10000 \
    -dname 'CN=YoRHa Local Debug,O=Private,C=GB'
fi
./gradlew :app:assembleDebug :app:lintDebug --no-daemon 2>&1 | tee validation/gradle-build.txt
./tools/validate.sh
mkdir -p dist
cp app/build/outputs/apk/debug/app-debug.apk dist/YoRHa_Expedition_Weather_1.3.1_debug.apk
