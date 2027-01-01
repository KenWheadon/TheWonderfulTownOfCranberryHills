# Bass, Pike & Roe, a commercial

**State: storyboard, waiting for a yes. There is no film yet.** Twenty seconds at Mr. Finley's firm, the paperwork people. Your paperwork is gone by five, because he is on fire. So are your divorce papers, the small print on your screen, and the folder of the next client.

- Storyboard: [storyboard.jpg](storyboard.jpg)
- Rough voices for the timing, all Kokoro: [`vo/`](vo/). Mr. Finley `am_onyx`, his boss `bf_emma`, Shrimp Detective a stand-in until his ElevenLabs voice is recorded
- Shrimp Detective's entrance: he is the client behind the folder marked EVIDENCE, in the background from shot 2. A hole burns in it, and there he is
- What is different about the ending: the spaghetti is still on fire, and the boss has the last word, "Gone by five."
- What lands on the spaghetti: his tie
- The book is Volume 3, with the draft title page as a stand-in cover

The firm is the one on the door in [The Other Side](../the-other-side/). The words are drafts by Claude.

## Set it up

Two kits meet here. Shrimp Detective, the spaghetti and the book are baked in the kit of the other commercials, and then stand in the office of [Final Form, the short](../on-fire/).

1. `setup_film.py sole-mates-shoes`, and put `bake_bps.py` and [`bakelib.py`](../../manga/source/film13/avatars/bakelib.py) in its `film/`. Run `python bake_bps.py OUT`.
2. `setup_avatar_film.py on-fire`. Rename its `film.py` to `onfire.py`, add the files of [`film/`](film/), put the baked files in `baked/`, and change `~/w` to the folder's path.
3. `python voices.py`, then `bps.py test 480 6 name@.9` once without `NOTEX`, which paints the textures.
4. `./B.sh 960 offer@1 evid@1.5`: single moments, at seconds in the shot, with fire. `story.py OUT.jpg`: the storyboard.

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.
