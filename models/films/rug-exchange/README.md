# Rug Exchange, a commercial

Twenty seconds of local television. A salesman in a loud suit and a loose hairpiece sells rugs that are pulled by hand, and he means it: Pig Man goes up feet first, then Granny, the gym guy and Pig Man go up all at once at the group rate. All sales are final. Then Shrimp Detective comes in from the side and names the crime.

The second of the commercials for the businesses that advertise in Shrimp Detective Volume 1, after [Tony's Pizza](../tonys-pizza/). Ken approved it as it is on Dec 29, 2026. How to make the next one: [the commercial guide](../../../COMMERCIAL-GUIDE.md).

Watch it here: [rug-exchange-commercial.mp4](rug-exchange-commercial.mp4), 0:20, 1280x720. It is not published yet.

## Set it up

```
python models/tools/setup_film.py rug-exchange
cd workspace/rug-exchange/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py)
- Storyboard: [storyboard.jpg](storyboard.jpg), the one Ken approved. In the film the words in shots 3 and 4 moved to the side, so they don't cover the rug.
- Voice recordings: [`vo/`](vo/), one file per line
- Word timings: [`words.json`](film/words.json)
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clip (CMU): 77_02
- Poly Haven: the same list as I Saw That

The mix uses no sound files. The jingle, the whip cracks, the thuds, the shot and the falling meatballs are all made in [`mix.py`](film/mix.py).

## Lore

- The shop is the one from [Rug Pull](../rug-pull/), now in daylight. The ticker over the door still says SHAG 0.00, PULLED.
- The salesman is new. His hairpiece is a rug too.
- "Rug pulls are a crime" is Ken's line.
- Shrimp Detective's entrance: in from the side, gun out, the same as in Tony's Pizza. Ken saw it and kept it.
- What lands on the spaghetti: the salesman's hairpiece.

## Voices

| Line | Who | Words | Voice |
|---|---|---|---|
| `r1` | The salesman | Rug Exchange! | Kokoro, shouted |
| `r2` | The salesman | Every rug pulled by hand! | Kokoro, shouted |
| `r3` | The salesman | Stand in the middle! | Kokoro, shouted |
| `r4` | The salesman | We do the rest! | Kokoro, shouted |
| `r5` | The salesman | Group rates! | Kokoro, shouted |
| `r6` | The salesman | All sales final! | Kokoro, shouted |
| `s1` | Shrimp Detective | Rug pulls are a crime. | Kokoro, his voice from [voices-kokoro.json](../../voices-kokoro.json) |
| `p1`, `p2` | Pig Man | a scream | Kokoro `am_onyx`, one held "aah" |
| `g2` | Granny | a scream | Kokoro `bf_isabella` |
| `b2` | The gym guy | a scream, the highest of the three | Kokoro `am_adam` |

The salesman is `am_puck+am_eric` at 60 to 40. [`sell.py`](film/sell.py) makes him shout and makes the screams. Shrimp Detective would use his ElevenLabs voice, but its download was blocked where this was made.

## Credits

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The end card has this line. The words on the picture are set in Luckiest Guy (Apache 2.0, [licence](../../licenses/font-luckiestguy-Apache-2.0.txt)). `film/cover-front.png` is the front of the book's [cover](../../manga/cover/), which is all rights reserved like the book. Everything else is in [CREDITS.md](../../CREDITS.md).
