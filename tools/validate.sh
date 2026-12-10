#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p validation
java -jar tools/official/wff-validator.jar 3 app/src/main/res/raw/watchface.xml 2>&1 | tee validation/wff-validation.txt
# Official validator sometimes exits 0 on invalid XML; enforce the actual reported result.
grep -q 'PASSED' validation/wff-validation.txt
! grep -q 'FAILED' validation/wff-validation.txt
java -jar tools/official/memory-footprint.jar \
  --watch-face app/build/outputs/apk/debug/app-debug.apk --schema-version 3 \
  --ambient-limit-mb 10 --active-limit-mb 100 \
  --apply-v1-offload-limitations --estimate-optimization 2>&1 | tee validation/memory-validation.txt
python3 tools/audit_layout.py > validation/layout-aod-audit-console.txt
python3 - <<'PY'
from pathlib import Path
from zipfile import ZipFile
import hashlib,json
apk=Path('app/build/outputs/apk/debug/app-debug.apk')
with ZipFile(apk) as z:
    dex=[p for p in z.namelist() if p.endswith('.dex')]
    same=z.read('res/raw/watchface.xml')==Path('app/src/main/res/raw/watchface.xml').read_bytes()
    assert not dex, f'WFF must be resource-only: {dex}'
    assert same, 'Packaged XML differs from validated source'
r={'apk_sha256':hashlib.sha256(apk.read_bytes()).hexdigest(),'dex_files':dex,'packaged_xml_matches_source':same}
Path('validation/apk-content.json').write_text(json.dumps(r,indent=2)+'\n')
print(r)
PY
