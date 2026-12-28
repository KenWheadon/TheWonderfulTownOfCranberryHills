#!/bin/bash
# chunk.sh : draft render, three shots at once; safe to stop and start again
cd ~/w; mkdir -p log; for s in ${*:-S14 S12 S09 S02 S01 S06 S04 S08 S11 S13 S10 S03 S07 S05}; do echo $s; done | xargs -P3 -I{} sh -c 'venv/bin/python film/film.py draft --shot {} --threads 2 >> log/d_{}.log 2>&1 || echo {} >> log/fail.txt'; echo DONE
