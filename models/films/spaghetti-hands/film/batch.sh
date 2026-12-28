#!/bin/bash
# renders missing frames for up to 9 minutes, then stops cleanly between frames
cd ~/w; export NT=2 STOP=$(( $(date +%s) + 540 ))
v/bin/python - > todo.txt <<'P'
import re,glob,os
n=dict((a,int(b)) for b,a in re.findall(r"@shot\((\d+).*?\)\ndef (s\d\d)",open('shots.py').read()))
for f in glob.glob('out/*.jpg'):
    if open(f,'rb').read()[-2:]!=b'\xff\xd9': os.remove(f)
for s in sorted(n):
    if sum(os.path.exists(f'out/{s}_{i:04d}.jpg') for i in range(n[s]))<n[s]: print(s)
P
cat todo.txt | tr '\n' ' '
xargs -a todo.txt -P 2 -I{} sh -c '[ $(date +%s) -lt $STOP ] && v/bin/python shots.py {} >> log_{}.txt 2>&1 || true'
ls out | wc -l
