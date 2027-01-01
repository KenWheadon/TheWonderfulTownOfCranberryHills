#!/bin/bash
# sing.sh [singers] : sings the parts at the same time, then puts them together
cd "$(dirname "$0")"; for w in ${1:-m k n b r}; do ../venv/bin/python song.py /home/user/kk $w 2>&1 | grep -v Warn & done; wait; ../venv/bin/python song.py /home/user/kk merge 2>&1 | grep -v Warn
