# Gummy Bear Emporium, the commercial: how to render it again
Built on the Sole Mates Shoes code. `gum.py`, `shots_gum.py`, `score_gum.py`, `vog.py`, `cuts.json` and the first lines of `shots.py` are this one's own.
- `shots_gum.py`: the shot list (9 shots, 23.5 s). Change one shot, delete its folder in `out/gum/hd/draft/`, render again.
- `gum.py`: the shop, the hole, the poster, the jars, the arms, the guy. It plugs itself into `v3.py`. Keys of a shot's `world`: `gone` (jars already stolen: numbers, or a fraction), `flap` (the poster, 0 to 1 over time), `arms` (who takes what, and when), `things` (held until `t1`, then the arm has it), `burst`, `crab`, `eel`, `book`.
- Jars are numbered row * 12 + column, from the bottom left. Columns 0 to 8 are left of the hole. Look at which jar stands behind the seller's head before an arm takes it: in a test the sleeve seemed to come out of his mouth.
- `Arm` builds a whole Tracksuit Crab to get one claw, and hides the rest of him. Before it did, his eyes looked out of the counter.
- `crab.py` is the Tracksuit Crab and `dryeel.py` with `dry/` is Dry Eye Eel, both alive in the film kit: call `pose()` and `done()` once per picture.
- `vog.py KOKORO_DIR`: makes the guy's lines, and cuts Shrimp Detective's out of `src/` with the times in `cuts.json`. Kokoro says "Emporiums" however it is asked, with a real S at the end. The last .17 s of `y1` are cut off for that reason.
- `hear3.py [LINES.json MIX.wav]`: two speech recognisers listen to every line, alone or in the mix, also as a phone in a noisy room plays it.
- `score_gum.py` takes the time of every theft from the shot list, so the sounds move with the shots.
- From the workspace folder: `film/b.sh gum S03 S06:1.2` stills; `film/strip3.sh gum S05` 5 small pictures a second of a shot, on one sheet; `film/hd.sh gum S01 S02` the real render at 1280x720, whatever is missing; `python film/mix3.py out/gum/mix.wav` sound; `AD=gum film/join3.sh gummy-bear-emporium` puts the words on and makes the full film and a phone copy; `story.py OUT.jpg` the storyboard page.
Motion data: mocap.cs.cmu.edu, NSF EIA-0196217.
