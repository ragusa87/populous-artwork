#!/bin/sh
# Rebuild the page's animations; "all" also rebuilds the bodies and the Shaman. See README.md "Rebuild".
set -e
cd "$(dirname "$0")"
[ "$1" = all ] && { python3 bodies.py > /dev/null; python3 shaman.py | cut -c1-40; }
python3 out.py | tail -1
python3 export.py | tail -9
