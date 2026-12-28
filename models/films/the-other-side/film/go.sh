#!/bin/bash
# four one-thread renders; finished frames are skipped on restart. film.py must have run once before so tex/ is complete
cd ~/w; export NOTEX=1
printf '%s\n' end lady wide after mid f1 lwalk truck case f2 f5 no2 speed screech hen button door f4 run shoe signal moved | xargs -P 4 -I{} sh -c 'v/bin/python film.py render 1 1280 4 {} >> log_{}.txt 2>&1'
echo ALLDONE > done.txt
