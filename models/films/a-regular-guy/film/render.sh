#!/bin/bash
# render.sh [S01 ...]: the finished pictures, four shots at once; pictures already there are kept
cd "$(dirname "$0")"; export FILM_VO="$PWD/../vo/"; L=("$@"); [ $# = 0 ] && L=(S13 S09 S12 S04 S03 S05 S01 S07 S11 S08 S02 S10 S06)
printf '%s\n' "${L[@]}" | xargs -P4 -I{} sh -c "${PY:-python} film.py draft --shot {} --res 1280x720 --threads 1 > ../log/r{}.txt 2>&1"; grep -l FAILED ../log/r*.txt; echo RENDER DONE
