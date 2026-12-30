# Gary's Snacks, a commercial

Eighteen seconds of a break room. Gary, the vending machine who tried to hide his ducks on a first date, has stopped hiding them. Hot ducks, cold ducks, diet ducks and a family size, and no complaints. Then there is one complaint, and it is behind the ducks.

One of the three commercials for Shrimp Detective Volume 2, with [Suds & Duds](../suds-and-duds/) and [First National Bank](../first-national-bank/). The business is one of those that advertise in Volume 1, and the last picture is the cover of Volume 2, "There's been a complaint." Ken approved the storyboard and the finished video on Dec 29, 2026. How to make the next one: [the commercial guide](../../../COMMERCIAL-GUIDE.md).

Watch it here: [garys-snacks-commercial.mp4](garys-snacks-commercial.mp4), 0:18, 1280x720. It is not published yet.

## Set it up

```
python models/tools/setup_film.py garys-snacks
cd workspace/garys-snacks/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line
- Word timings: [`words.json`](film/words.json)
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clip (CMU): 77_02 for standing

The mix uses no sound files. The plinky tune, the quacks, the flap, the giant duck's landing and the shot are all made in [`mix.py`](film/mix.py). Its levels are checked, but nobody had listened to it when it was put here.

## Lore

- Gary, his bow tie and his ducks are from [Duck Machine](../duck-machine/). There he was ashamed of the ducks.
- The hot duck and the cold duck stand on the same shelf. Only the light changes.
- The diet duck is a duck that is flat from the front.
- The sign on Gary's forehead says NO COMPLAINTS, then 1 COMPLAINT. "There's been a complaint." is the line on the cover of Volume 2.
- Shrimp Detective's entrance is new: he is one of the goods. His trench coat is behind the ducks from the first shot, and the shot comes from inside the machine.
- What lands on the spaghetti: Gary's bow tie. The ducks go free, and one of them moves into his hat.

The words are drafts by Claude for Ken to change.

## Voices

| Line | Who | Words | Voice |
|---|---|---|---|
| `v1` | Gary | Gary's Snacks! | Kokoro, pushed like a TV ad |
| `v2` | Gary | Hot ducks! Cold ducks! | Kokoro, pushed like a TV ad |
| `v3` | Gary | Diet ducks! | Kokoro, pushed like a TV ad |
| `v4` | Gary | Family size! | Kokoro, pushed like a TV ad |
| `v5` | Gary | No complaints! | Kokoro, pushed like a TV ad |
| `s1` | Shrimp Detective | There's been a complaint. | Kokoro, his voice from [voices-kokoro.json](../../voices-kokoro.json) |

Gary is `af_aoede+af_sky`, three semitones down, the stand-in voice from [voices-kokoro.json](../../voices-kokoro.json). [`say_ads.py`](film/say_ads.py) records the lines in [`lines.json`](film/lines.json). Both characters have ElevenLabs voices, but ElevenLabs was not connected where this was made.

## Credits

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The end card has this line. The words on the picture are set in Luckiest Guy (Apache 2.0, [licence](../../licenses/font-luckiestguy-Apache-2.0.txt)). `film/cover-front.png` is the front cover of Volume 2, which is all rights reserved like the book. Everything else is in [CREDITS.md](../../CREDITS.md).
