#!/bin/bash
# board.sh S01 S02 ... : storyboard pictures, three shots at a time
cd "$(dirname "$0")"; for s in "$@"; do rm -rf ../out/board/$s; done
printf '%s\n' "$@" | xargs -P 3 -I{} bash -c '../venv/bin/python film.py board --shot {} > ../t/log/b_{}.txt 2>&1; grep -E "Error|error:" ../t/log/b_{}.txt | tail -2'; echo done
