# Dry Clean Only: how to render it again
Built on the code of the [Tracksuit Suits commercial](../../tracksuit-suits/film/README.md), whose notes on `trk.py`, `crab.py` and `dryeel.py` hold here too. This film's own files are `dco.py`, `shots_dco.py`, `score_dco.py`, `vo_dco.py`, `tracksuit.py` and `card.py`. `wpig.py` is from [Well, Well, Well](../../well-well-well/).

**It needs two workspaces**, because Dry Eye Eel and the cloth of every tracksuit come from the avatar films:

```
python models/tools/setup_film.py dry-clean-only
python models/tools/setup_avatar_film.py blind-spot
export AVATAR_WS=/full/path/to/workspace/blind-spot
```

- `shots_dco.py`: the shot list. Change one shot, delete its folder in `out/dco/hd/draft/`, render again.
- `dco.pig`: Pig Man. `wear='overalls'`, `'trunks'` (with the shower cap) or `'track'`; `mud=1`; `drips=(seconds)` lets drops fall off the end of his nose.
- `dco.clown`: Cheeto Clown in a white tracksuit. `dust` from 0 to 1, or a function of time, turns it orange.
- `bag=dict(H=)` puts a person in a garment bag, `hook=` gives them a hanger, `flat=` presses them. `tag=dict(...)` is the $19 tag.
- `tracksuit.py` fits the eel's tracksuit on anybody of the folk kind. The first run writes two `outfit_track_*.pack` files into the shared kit. Leave them out of a commit.
- The sign, the two flaps and the ceiling rail are part of the set `track` here (`world=dict(flap=, slot=)`).
- `vo_dco.py KOKORO_DIR [lines]`: every voice.
- From the workspace folder: `film/b.sh dco S03 S06:1.2` stills; `film/strip3.sh dco S05` movement; `film/hd.sh dco S01 S02` the real render, three shots at once, safe to stop and start; `python film/card.py out/dco/hd/draft/S25 2.6` the end card, which is drawn and not rendered; `AD=dco python film/mix3.py out/dco/mix.wav` sound; `AD=dco film/join3.sh dry-clean-only` the film and a phone copy; `FINAL=1 AD=dco python film/story.py OUT.jpg` the storyboard.
- `hear3.py LINES.json MIX.wav` has two speech recognisers listen to every line, also as a phone would play it. Short words of the eel's are the first to go under, so the music drops further below the voices here than in the commercial.
- The eel's face turns away from the lens easily. Look at each of his shots in a movement strip before rendering.
