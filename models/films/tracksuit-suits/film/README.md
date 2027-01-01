# Tracksuit Suits, the commercial: how to render it again
Built on the code of the three Volume 3 commercials ([Sole Mates Shoes](../../sole-mates-shoes/film/README.md) has the notes for `film.py`, `supers.py`, `actor.py` and the scripts). This one's own files are `trk.py`, `shots_trk.py`, `score_trk.py`, `vo_trk.py`, `crab.py`, `dryeel.py` and the folder `dry/`.

**It needs two workspaces**, because Dry Eye Eel's body, clothes and painted skin come from the avatar films:

```
python models/tools/setup_film.py tracksuit-suits
python models/tools/setup_avatar_film.py blind-spot
export AVATAR_WS=/full/path/to/workspace/blind-spot
```

- `shots_trk.py`: the shot list (11 shots, 30.2 s). Change one shot, delete its folder in `out/trk/hd/draft/`, render again.
- `dryeel.py`: Dry Eye Eel and his gummy bears inside a film of the other kind. His modules have the same names as this film's own (`eel.py`, `cast.py`), so they live in `dry/` and are imported apart. `E=dryeel.make()`, then once per picture `E.put(x,y,yaw)`, his hands, and `E.done(t,open=,head=(forward,up,left),pitch=,lid=)`.
- `crab.py`: the Tracksuit Crab, as in The Gummy Hoard. `Crab('dad').pose(...)` once per picture.
- `trk.body(colour)` is a person in a tracksuit without a head, and `trk.Shr` puts Shrimp Detective's head on one. `trk.suit(colour)` is the cloth. `trk.mannequin`, `trk.rail` (tracksuits on hangers), `trk.jar`, `trk.hole`, `trk.Zip` (a zip that closes over the lens) and `trk.Drape` (an empty tracksuit that falls and lies over a heap) are new.
- Keys in a shot: `crab`, `eel` and `shr` are functions of time that give a pose; `eeljar`, `stream` (bears that fly into his mouth), `gbear`, `burst`, `zip`, `noodles`, `boom` (the crab turns to spaghetti), `piles`.
- The mouths: keep `mouth` and `open` at 0 while somebody speaks. A fixed value there hides the lip movement.
- `vo_trk.py KOKORO_DIR [lines]`: the crab and the eel. Shrimp Detective's line is ElevenLabs.
- From the workspace folder: `film/b.sh trk S03 S06:1.2` stills; `film/strip3.sh trk S05` movement; `film/hd.sh trk S01 S02` the real render; `AD=trk python film/mix3.py out/trk/mix.wav` sound; `AD=trk film/join3.sh tracksuit-suits-commercial` the film and a phone copy; `AD=trk python film/story.py OUT.jpg` the storyboard.
- `cover-3.png` is the front of Volume 3's approved cover, cut from its preview. The five earlier Volume 3 commercials still have the draft title page there.
- A picture takes about 19 s on four slow processor cores, and three shots at once are no faster per picture than one: about 3 hours for the film.
