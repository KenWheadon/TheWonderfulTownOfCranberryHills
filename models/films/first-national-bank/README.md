# First National Bank, a commercial

Twenty seconds at the counter. Brenda the teller never blinks and never raises her voice. Your savings are kept warm, because they are burgers. Interest is paid in pickles. The bank cooks its own books, on a grill. There are two covered dishes on the counter, and she only talks about one of them.

One of the three commercials for Shrimp Detective Volume 2, with [Gary's Snacks](../garys-snacks/) and [Suds & Duds](../suds-and-duds/). The business is one of those that advertise in Volume 1, and the last picture is the cover of Volume 2, "There's been a complaint." Ken approved the storyboard on Dec 29, 2026. How to make the next one: [the commercial guide](../../../COMMERCIAL-GUIDE.md).

**In progress on Dec 29, 2026.** The storyboard, voices, code and sound are here and the pictures are being rendered. The video is not here yet.

## Set it up

```
python models/tools/setup_film.py first-national-bank
cd workspace/first-national-bank/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line
- Word timings: [`words.json`](film/words.json)
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clip (CMU): 77_02 for standing

The mix uses no sound files. The slow vibraphone tune, the splat, the sizzle, the lids and the shot are all made in [`mix.py`](film/mix.py). Its levels are checked, but nobody had listened to it when it was put here.

## Lore

- Brenda and her bank are from [Shell Company](../shell-company/), and the counter is the one from [No Standing](../no-standing/).
- The loan stamp lands on a cheeseburger.
- The account book on the grill is flipped like a patty.
- Shrimp Detective's entrance is new: he is under the other lid. The covered dish is beside her from the first shot, and his feelers stick out of it before she lifts it.
- "Cooking the books is a crime." is his last line. Then the lid drops back over him.
- What lands on the spaghetti: Brenda's red glasses.

The words are drafts by Claude for Ken to change.

## Voices

| Line | Who | Words | Voice |
|---|---|---|---|
| `b1` | Brenda | First National Bank. | Kokoro, flat and close, not pushed |
| `b2` | Brenda | Your savings. Kept warm. | Kokoro, flat and close, not pushed |
| `b3` | Brenda | We pay interest. In pickles. | Kokoro, flat and close, not pushed |
| `b4` | Brenda | We cook our own books. | Kokoro, flat and close, not pushed |
| `b5` | Brenda | Well done. | Kokoro, flat and close, not pushed |
| `s1` | Shrimp Detective | Cooking the books is a crime. | Kokoro, his voice from [voices-kokoro.json](../../voices-kokoro.json) |

Brenda is `af_bella+af_sky`, two semitones down, the stand-in voice from [voices-kokoro.json](../../voices-kokoro.json). [`say_ads.py`](film/say_ads.py) records the lines in [`lines.json`](film/lines.json). Both characters have ElevenLabs voices, but ElevenLabs was not connected where this was made.

## Credits

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The end card has this line. The words on the picture are set in Luckiest Guy (Apache 2.0, [licence](../../licenses/font-luckiestguy-Apache-2.0.txt)). `film/cover-front.png` is the front cover of Volume 2, which is all rights reserved like the book. Everything else is in [CREDITS.md](../../CREDITS.md).
