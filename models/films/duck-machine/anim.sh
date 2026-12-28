#!/bin/bash
# anim.sh SHOT t1,t2,.. : small stills to judge movement
~/w/venv/bin/python ~/w/film/film.py board --spp 4 --res 432x243 --out ~/w/out/an --shot $1 --at $2 > ~/w/t/a_$1.txt 2>&1 || echo FAIL $1
