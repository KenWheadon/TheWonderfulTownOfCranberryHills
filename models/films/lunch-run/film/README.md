# Lunch Run: how to render it again
Built on the Tandem code. `setup_film.py lunch-run` puts everything in place. Run the scripts from this folder.
- `film.py`: the 19 shots, one function each, and the renderer. `film.py board --shot S13 --at 1.6` one still; `film.py strip --shot S05 --every 3` small quick pictures for the movement; `film.py final` every picture. Pictures on disk are skipped, so delete a shot's folder in `out/final/` to redo it. A picture took 2 to 10 seconds on 4 cores.
- `skip=17` on S16 leaves out its first 17 pictures: the action starts earlier than the cut.
- `town.py`: `town(x0,x1,k)` is a street that can run downhill (`k` is the slope). `slab` is a rug lying or folded, `yanked` a rug that streams from a hand, `puffs` dust.
- `lrset.py`: grass, trees, shrubs, lamps, sky and billboard made in code, for a computer that cannot reach Poly Haven. `cover()` is the manhole lid.
- `folk.py`: Tandem's, plus `pig_head()` and `neck_tube()` for the second head, `bright_eyes()`, and a `wide` expression (eyes wide open).
- `film.py` also has the poses for riding, standing up on the pedals and lying in the sandwich (`prone_pose`), and `Load`, the pile on the back seat.
- Voices: `cutvo.py` cuts the lines out of the takes in `vo/raw/`, evens them out and writes `words.json`. To use another take, change its row there.
- Sound: `mix.py ../out/mix.wav`. It plays the tuba, banjo and whistle tune, and makes the clops, creaks, honks and boings itself. The other effects are recordings that are not in the repository, so set up afresh they are silent until you fill in `sfx/` (see [SOUNDS.md](../../../SOUNDS.md)). The film in this folder has them.
- The film was mixed to -16 LUFS. The guide now asks for about -14, so raise it at the next recut.
- `hear.py ../out/mix.wav lines.json`: two speech recognisers listen to every line, alone, in the mix and through a small speaker. The first take of "I'm the ham!" came back as something rude, so another take is used. `lines.json` has where each line starts in the film, and how long it is. Setting up the recognisers: see [Lunch Ends at Two](../../lunch-ends-at-two/film/README.md).
- `join.sh`: title, black, sound, finished mp4. `PY=path/to/python join.sh` if Python is not `python3`. `storyboard.py OUT.jpg`: the storyboard page, from the finished pictures.
- The titles use the Inter font from `/usr/share/fonts/opentype/inter/`.
- Nobody has listened to the film by ear yet. The grunts and the music are the parts to check.
