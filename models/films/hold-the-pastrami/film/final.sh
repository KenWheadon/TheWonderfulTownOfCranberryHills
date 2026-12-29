#!/bin/bash
# final.sh "S01 S02": every picture, three shots at a time; pictures already there are kept
cd ~/w; echo "$1" | tr ' ' '\n' | xargs -P3 -I{} sh -c 'venv/bin/python film/film.py draft --shot {} --threads 2 --res 960x540 --spp 3 > log/f_{}.log 2>&1 && echo ok {} >> log/final.ok || echo FAIL {} >> log/final.ok'
