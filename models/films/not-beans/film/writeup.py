"""writeup.py : prints the shot table for README.md and the shot by shot part of SCRIPT.md, from shots.py"""
import sys; from shots import SHOTS
if sys.argv[1]=='table':
    print('| Shot | Name | Seconds | What happens |\n|---|---|---|---|'); [print(f"| {s['id']} | {s['name']} | {s['s']} | {s['what']} |") for s in SHOTS]
else: [print(f"**{i+1}. {s['name']}** ({s['size'].lower()}, {s['s']} s)\n\n{s['what']}\n") for i,s in enumerate(SHOTS)]
