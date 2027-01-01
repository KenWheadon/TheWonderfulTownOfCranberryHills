# Bass, Pike & Roe, a commercial

Twenty seconds at Mr. Finley's firm, the paperwork people. Your paperwork is gone by five, because he is on fire. So are your divorce papers, the small print on your own screen, and the folder of the next client.

A commercial for Shrimp Detective Volume 3, like [Melikoi](../melikoi-also-a-detective/), [Doreen's Diner](../doreens-diner/) and [Sole Mates Shoes](../sole-mates-shoes/). The firm is the one on the door in [The Other Side](../the-other-side/). **Volume 3 has no cover yet**, so the book in the last picture wears the draft title page of the [rough book](../../manga/VOLUME-3.md). The storyboard was approved as is on Jan 1, 2027, and the finished film the same day.

Watch it here: [bass-pike-and-roe-commercial.mp4](bass-pike-and-roe-commercial.mp4), 0:20, 1280x720. It is not published yet.

- Storyboard: [storyboard.jpg](storyboard.jpg)
- Code: [`film/`](film/), all eight shots in [`bps.py`](film/bps.py)
- Voice recordings: [`vo/`](vo/), one file per line

The mix uses no sound files. Mr. Finley's walking bass from [Final Form](../on-fire/), twice as fast, the go-kart, the paper, the fires, the shot and the wet slump are all made in [`mix.py`](film/mix.py). Its levels are checked, and two speech recognisers understand the lines in it, but nobody had listened to it when it was put here.

## Lore

- Shrimp Detective's entrance: he is the next client, behind a folder marked EVIDENCE, in the background from shot 2. Mr. Finley takes hold of it, a hole burns open, and there he is.
- Mr. Finley is the first who is still on fire as spaghetti.
- What lands on the spaghetti: his tie.
- The clock on the wall goes from nine minutes to five to five.
- "Destroying evidence is a crime." is Shrimp Detective's last line, but the boss has the last word: "Gone by five."

The words are drafts by Claude for Ken to change.

## Voices

| Line | Who | Words | Voice |
|---|---|---|---|
| `f1` | Mr. Finley | Bass, Pike and Roe! | Kokoro `am_onyx` |
| `f2` | Mr. Finley | Your paperwork? Gone by five! | Kokoro |
| `f3` | Mr. Finley | Divorce papers? | Kokoro |
| `f4` | Mr. Finley | Gone! Still married! | Kokoro |
| `f5` | Mr. Finley | Small print? Gone! | Kokoro |
| `f6` | Mr. Finley | Evidence? Gone! | Kokoro |
| `s1` | Shrimp Detective | Destroying evidence is a crime. | ElevenLabs, Vane |
| `b1` | His boss | Gone by five. | Kokoro `bf_emma` |

`s1`: model `eleven_v4`, one take, `[dry, tired, deadpan] Destroying evidence is a crime.` In `f1`, "Bass" is spelled out in sounds in [`voices.py`](film/voices.py), or Kokoro says the guitar instead of the fish.

## Set it up

Two kits meet here. Shrimp Detective, the spaghetti and the book move in the kit of the other commercials, are saved as plain meshes with a place for every point in every picture, and then stand in the office of [Final Form, the short](../on-fire/). `setup_avatar_film.py` does not know this film yet.

1. `setup_film.py sole-mates-shoes`. This is `~/sole`. Put `bake_bps.py`, `move_bps.py`, `spag_bps.py` and [`bakelib.py`](../../manga/source/film13/avatars/bakelib.py) in its `film/`, and `vo/s1.mp3` in `vo_bps/`.
2. `setup_avatar_film.py on-fire`. This is `~/w`. Rename its `film.py` to `onfire.py`, add the files of [`film/`](film/), and change `~/w` and `~/sole` in them to the real paths. Run `voices.py`, and put `s1.mp3` in `tts/`.
3. In `~/sole/film`: `bake_bps.py ~/w/baked`, then `move_bps.py ~/w/baked/mv CLIP` for `read`, `evid` and `line`.
4. `pts.py` writes `pts.npy`, points on Mr. Finley's skin at the moment of the shot, and `spag_bps.py ~/w/baked/mv/pts.npy ~/w/baked/mv` (in `~/sole/film`) turns them to spaghetti that falls.
5. `bps.py test 480 6 name@.9` once without `NOTEX`, which paints the textures.

Then:

- `./B.sh 960 offer@1 evid@1.5`: single moments, at seconds in the shot, with fire. `./S.sh evid 5`: every fifth picture of a shot on one sheet.
- `batch.py 0 7000`, three at the same time: the pictures, about 29 seconds each on one core. Then `fxall.py 3` (fire), `mix.py mix.wav`, `join.py NAME`.

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The words on the picture are set in Luckiest Guy (Apache 2.0, [licence](../../licenses/font-luckiestguy-Apache-2.0.txt)). The book's cover is all rights reserved like the book. Everything else is in [CREDITS.md](../../CREDITS.md).
