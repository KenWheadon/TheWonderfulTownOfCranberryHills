#!/bin/bash
# tests several shots in parallel, then tiles them
cd ~/w; rm -f /tmp/test/*
printf '%s\n' "$@" | xargs -P 3 -I{} sh -c 'v/bin/python shots.py test $(echo {} | tr : " ") > /tmp/log_$(echo {} | cut -c1-3).txt 2>&1 || true'
for s in "$@"; do grep -E "Error|line [0-9]+, in|sim" /tmp/log_${s:0:3}.txt | tail -4; done
v/bin/python - <<'P'
from PIL import Image; import glob
f=sorted(glob.glob('/tmp/test/*.jpg')); W=Image.new('RGB',(1440,270*((len(f)+2)//3)))
for i,p in enumerate(f): W.paste(Image.open(p),(i%3*480,i//3*270))
W.save('/tmp/sheet.jpg',quality=90)
P
