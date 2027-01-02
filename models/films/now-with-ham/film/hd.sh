#!/bin/bash
# hd.sh : every picture of the film, three shots at a time; pictures that exist are kept
cd "$(dirname "$0")"; printf '%s\n' ${@:-S10 S08 S09 S07 S11 S12 S01 S06 S05 S04 S03 S02} | xargs -P 3 -I{} sh -c "python film.py draft --shot {} --res 1280x720 --spp 12 > ../out/{}.hdlog 2>&1; grep -A12 'Traceback\|FAILED' ../out/{}.hdlog | tail -14"
