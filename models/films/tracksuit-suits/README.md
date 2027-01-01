# Tracksuit Suits, a commercial

Thirty seconds in a shop that sells nothing but tracksuits. The Tracksuit Crab does the selling. His business partner, Dry Eye Eel, eats the free gummy bears, which come through a hole in the wall from the Gummy Bear Emporium next door.

Made for Shrimp Detective Volume 3. **Volume 3 has no cover yet**, so the book in the last picture wears the draft title page of the [rough book](../../manga/VOLUME-3.md). The storyboard was approved on Jan 1, 2027. How to make the next one: [the commercial guide](../../../COMMERCIAL-GUIDE.md).

Watch it here: [tracksuit-suits-commercial.mp4](tracksuit-suits-commercial.mp4), 0:30, 1280x720. It is not published yet.

## Set it up

It needs two workspaces: see [`film/README.md`](film/README.md).

- Code: [`film/`](film/), shot list in [`shots_trk.py`](film/shots_trk.py)
- Storyboard: [storyboard.jpg](storyboard.jpg), with the pictures and times of the finished film
- Voice recordings: [`vo/`](vo/), one file per line, and [`src/`](src/), the ElevenLabs recording
- Word timings: [`words.json`](film/words.json)

The mix uses no sound files. The dance music, the vacuum cleaner that is a fish, the zip, the shot and the slurp are all made in [`mix3.py`](film/mix3.py) and [`score_trk.py`](film/score_trk.py). Its levels are checked, and two speech recognisers listened to every line in it, but nobody had listened to it when it was put here.

## Lore

- The shop is new. It belongs to the Tracksuit Crab and Dry Eye Eel together, and both wear what they sell.
- The gummy bears are stolen. The jars say GUMMY BEAR EMPORIUM, and the hole in the wall goes there.
- "Gummy bear. Lime." is the "Cherry." of [Dry Eye Eel](../dry-eye-eel/): eyes shut, he thinks of one, and bites the air.
- Shrimp Detective's entrance: he is the middle mannequin, in a beige tracksuit and his own hat, in every shot of the shop from the first one.
- Dry Eye Eel never opens his eyes again. He bites where the bear was, and gets his business partner. "Crab."
- What lands on the spaghetti: the crab's tracksuit.

The idea, the business and "Gummy bear. Lime." are the creator's. The other words are drafts by Claude.

## Voices

| Line | Who | Words | Voice |
|---|---|---|---|
| `c1` | Tracksuit Crab | Tracksuit Suits! | Kokoro |
| `c2` | Tracksuit Crab | We LOVE tracksuits! | Kokoro |
| `e1` | Dry Eye Eel | Dry clean only. | Kokoro |
| `c3` | Tracksuit Crab | And YOU need a tracksuit! | Kokoro |
| `c4` | Tracksuit Crab | Come in today, and you might get a gummy bear! | Kokoro |
| `c5` | Tracksuit Crab | If we don't eat them first! | Kokoro |
| `e2` | Dry Eye Eel | Gummy bear. | Kokoro |
| `e3` | Dry Eye Eel | Lime. | Kokoro |
| `s1` | Shrimp Detective | Grand theft gummy. | ElevenLabs |
| `e4` | Dry Eye Eel | Crab. | Kokoro |

The crab and the eel are both `bm_lewis`, 2.5 and 1.3 semitones down, as in their own films. Shrimp Detective is Vane, model `eleven_v4`, one take: `[dry, tired, deadpan] Grand theft gummy.`

## Credits

Nobody in it moves by motion capture, so the last picture has no credit line. The words on the picture are set in Luckiest Guy (Apache 2.0, [licence](../../licenses/font-luckiestguy-Apache-2.0.txt)). `film/cover-3.png` is the draft title page of Volume 3, which is all rights reserved like the book. Everything else is in [CREDITS.md](../../CREDITS.md).
