#!/bin/bash
# queue.sh SHOT... : the finished pictures, four shots at a time; what is on disk is skipped
cd ~/w/film; export MB=2 GB=1; echo $@ | tr ' ' '\n' | xargs -P ${N:-4} -I{} sh -c 'nice -n 5 python film.py draft --shot {} --threads 1 --spp 3 --res 640x360 > ../log/d_{}.txt 2>&1; grep -m1 "FAILED\|Error" ../log/d_{}.txt'
