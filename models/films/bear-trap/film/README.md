# Bear Trap: how to render it again
Built on the code of the Gummy Bear Emporium commercial. `trap.py`, `shots_trap.py`, `score_trap.py`, `vo_trap.py` and `script.py` are this one's own. `dry/` is Dry Eye Eel.
- `shots_trap.py`: the shot list (31 shots, 95.6 s). Change one shot, delete its folder in `out/trap/hd/draft/`, render again.
- `trap.py`: everything that moves and is not the guy. A shot's `world` has the height of the cage, how far the door is open, the jar and how full it is, the key, the poster. Every value can be a number or a function of time.
- `Path` in `trap.py`: a line through the room for the eel's neck. `head(d)` puts his head `d` metres along it and the neck behind it, so he goes the same way out as in. `IN`, `OUT`, `TOJAR`, `EAR`, `LOOP` and `HOMEP` are the ways he goes.
- `clear(cam)`: where to stand in the cage so that no bar is in front of his face, seen from that camera.
- From the workspace folder: `film/b.sh trap S03 S06:1.2` stills; `film/strip3.sh trap S05` 5 small pictures a second of a shot, on one sheet; `film/hd.sh trap S01 S02` the real render at 960x540, whatever is missing, about three hours for the whole film on four cores; `python film/mix3.py out/trap/mix.wav` sound; `AD=trap film/join3.sh bear-trap` puts the words on and makes the full film and a phone copy; `python film/story.py OUT.jpg` the storyboard page; `python film/script.py SCRIPT.md` the script.
- `vo_trap.py KOKORO_DIR [lines]`: makes the voices.
- `hear3.py [LINES.json MIX.wav]`: two speech recognisers listen to every line.

What took a second try:

- Kokoro lets a short word ring on, so the recognisers heard "limes", "greens", "pineapples" and "show me in". `crisp()` takes .08 to .15 s off the end and keeps the length, so the lips still fit.
- Two shots at once wrote the eel's skin to the same file and he came out pink. `dry/eel.py` now writes it beside the old one and swaps them.
- His snout came through the poster before it lifted. He starts half a metre further back.
- `nice` may do nothing inside a container. Anything else that runs beside the render takes its share, so stop it first.

Motion data: mocap.cs.cmu.edu, NSF EIA-0196217.
