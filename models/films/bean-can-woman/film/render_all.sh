#!/bin/bash
# four one-thread renders side by side; restarting skips finished frames
cd ~/w; export NT=1
printf '%s\n' b01 b16 b03 b18 b07 b17 b05 b13 b14 b11 b09 b12 b10 b15 b08 b06 b02 b04 | xargs -P 4 -I{} sh -c 'v/bin/python film.py {} >> log_{}.txt 2>&1'
echo ALLDONE >> done.txt
