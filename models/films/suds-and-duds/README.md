# Suds & Duds, a commercial

Twenty seconds in Dot's laundromat. Suds & Duds gets pastrami out, washes dirty money, dries it extra fluffy and asks no questions. One of the coats on the rail does.

One of the three commercials for Shrimp Detective Volume 2, with [Gary's Snacks](../garys-snacks/) and [First National Bank](../first-national-bank/). The business is one of those that advertise in Volume 1, and the last picture is the cover of Volume 2, "There's been a complaint." Ken approved the storyboard on Dec 29, 2026. How to make the next one: [the commercial guide](../../../COMMERCIAL-GUIDE.md).

**In progress on Dec 29, 2026.** The storyboard, voices, code and sound are here and the pictures are being rendered. The video is not here yet.

## Set it up

```
python models/tools/setup_film.py suds-and-duds
cd workspace/suds-and-duds/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line
- Word timings: [`words.json`](film/words.json)
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clip (CMU): 77_02 for standing

The mix uses no sound files. The bubbly tune, the slaps, the squeak on the glass, the money coming out of the dryer and the shot are all made in [`mix.py`](film/mix.py). Its levels are checked, but nobody had listened to it when it was put here.

## Lore

- Dot and her laundromat are from [Loose Change](../loose-change/), where the Cyclops ruined the whites with pastrami. That is why she knows how to get it out.
- A sock is stuck to her head for the whole commercial and nobody says so.
- The money is $100 notes, and they come out of the dryer as fluffy as towels.
- Shrimp Detective's entrance is new: he hangs on the rail between the other coats from the first shot, with his back to us and his hat on.
- "Money laundering is a crime. Even on cold." is his last line.
- What lands on the spaghetti: the sock.

The words are drafts by Claude for Ken to change.

## Voices

| Line | Who | Words | Voice |
|---|---|---|---|
| `q1` | Dot | Suds and Duds! | Kokoro, pushed like a TV ad |
| `q2` | Dot | We get pastrami out! | Kokoro, pushed like a TV ad |
| `q3` | Dot | Dirty money? We wash it! | Kokoro, pushed like a TV ad |
| `q4` | Dot | Extra fluffy! | Kokoro, pushed like a TV ad |
| `q5` | Dot | No questions asked! | Kokoro, pushed like a TV ad |
| `s1` | Shrimp Detective | Money laundering is a crime. Even on cold. | Kokoro, his voice from [voices-kokoro.json](../../voices-kokoro.json) |

Dot is `af_bella+bf_lily`, one semitone up, the stand-in voice from [voices-kokoro.json](../../voices-kokoro.json). [`say_ads.py`](film/say_ads.py) records the lines in [`lines.json`](film/lines.json). Both characters have ElevenLabs voices, but ElevenLabs was not connected where this was made.

## Credits

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The end card has this line. The words on the picture are set in Luckiest Guy (Apache 2.0, [licence](../../licenses/font-luckiestguy-Apache-2.0.txt)). `film/cover-front.png` is the front cover of Volume 2, which is all rights reserved like the book. Everything else is in [CREDITS.md](../../CREDITS.md).
