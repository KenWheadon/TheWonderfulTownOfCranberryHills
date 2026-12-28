#!/bin/bash
# two renders side by side, two cores each; restarting skips finished frames
cd ~/w; export NT=2
printf '%s\n' s14 s09 s16 s17 s01 s02 s11 s05 s04 s08 s10 s03 s06 s07 s13 s12 s15 | xargs -P 2 -I{} sh -c 'v/bin/python shots.py {} >> log_{}.txt 2>&1'
echo ALLDONE
