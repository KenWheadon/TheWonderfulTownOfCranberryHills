#!/bin/bash
# four one-thread renders; finished frames are skipped on restart
cd ~/w
printf '%s\n' cool f14 wide ceil f5 plant f2 desc b4 f11 sign f3 f10 b2 f12 up b3 sand f1 d1 snap1 yank fall clock snap2 snap3 | xargs -P 4 -I{} sh -c 'v/bin/python film.py render 1 1280 4 {} >> log_{}.txt 2>&1'
echo ALLDONE > done.txt
