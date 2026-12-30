#!/bin/bash
# render.sh MODE PROCS SHOTS... : several shots at once, one core each; pictures already on disk are kept, so it can be stopped and started
cd "$(dirname "$0")"; MO=$1; PR=$2; shift 2
printf "%s\n" "$@" | xargs -P $PR -I{} sh -c "../venv/bin/python film.py $MO --shot {} --threads 1 > ../log/r_{}.log 2>&1 || echo FAIL {} >> ../log/render.bad"
echo done > ../log/render.done
