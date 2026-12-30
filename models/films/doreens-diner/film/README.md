# Doreen's Diner, the commercial: how to render it again
Built on the Dennis, Attorney at Law code, with the diner from Lunch Ends at Two. The three Volume 3 commercials share their code: only `shots_din.py`, `score_din.py` and the first line of `shots.py` are this one's own. `setup_film.py doreens-diner` puts everything in place.
- `shots_din.py`: the shot list (11 shots, 21.1 s). `shotkit.py` has what the three lists share. Change one shot, delete its folder in `out/din/hd/draft/`, render again.
- `v3.py`: the sets, people and props of all three.
- `v3.diner()` is the diner from Lunch Ends at Two with new signs and a kitchen shelf. `v3.pancakes()`, `v3.menu()` and `v3.web()` (cobwebs between any three points) are new.
- New keys in a shot's `world`: `pour` for honey out of the beehive, `beeson` for bees that have moved in on somebody else, `web`.
- `actor.py` can move somebody along a path (`path`), change the pose after everything else (`post`, used for sitting) and lift one leg (`legs`).
- `supers.py`: the yellow words. Styles: `sell` with `top`, `mid`, `left` or `right` added to move them, `credit`, `creditleft`.
- `vo3.py KOKORO_DIR [lines]`: makes and cuts every voice. Needs `pip install kokoro-onnx pyworld scipy`.
- `hear3.py [LINES.json MIX.wav]`: two speech recognisers listen to every line, alone or in the mix, also as a phone in a noisy room plays it.
- In the rendered film a mouth opens for the words only: `film.py` turns the `aa` in a shot's `face` down as soon as the line is recorded. The stills for a storyboard keep it.
- From the workspace folder: `film/b.sh din S03 S06:1.2` stills; `film/strip3.sh din S05` 5 small pictures a second of a shot, on one sheet; `film/hd.sh din S01 S02` the real render at 1280x720, whatever is missing; `mix3.py out/din/mix.wav` sound; `AD=din film/join3.sh doreens-diner-commercial` puts the words on and makes the full film and a phone copy; `story.py OUT.jpg` the storyboard page.
- Where this was made, Poly Haven could not be reached, so `brushed_concrete` and `wood_floor` were stand-ins made from the `clay_plaster` and `dark_wooden_planks` in this repository. With the real ones the walls and floors look slightly different.
Motion data: mocap.cs.cmu.edu, NSF EIA-0196217.
