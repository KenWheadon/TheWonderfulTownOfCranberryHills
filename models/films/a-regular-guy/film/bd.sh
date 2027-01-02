#!/bin/bash
# bd.sh S01 S02 ... : board pictures, four at a time
cd "$(dirname "$0")"; for s in "$@"; do rm -f ../out/board/$s/*.png; done
printf '%s\n' "$@" | xargs -P4 -I{} sh -c "${PY:-python} film.py board --shot {} --threads 1 > ../log/{}.txt 2>&1"; grep -A14 FAILED ../log/S*.txt | grep -E "FAILED|Error|acts.py"
