# Tony's Pizza, a commercial

Twenty seconds of local television. The cook bursts up from under his own counter and sells free spit, extra spit, half-price floor pizza and no substitutions. Then Shrimp Detective comes in from the side and makes one substitution.

The first of the commercials for the businesses that advertise in Shrimp Detective Volume 1. Ken approved it as it is on Dec 29, 2026: "perfect, amazing, it's great". **How to make the next one: [the commercial guide](../../../COMMERCIAL-GUIDE.md)**, written from this film.

Watch it here: [tonys-pizza-commercial.mp4](tonys-pizza-commercial.mp4), 0:20, 1280x720. It is not published yet.

## Set it up

```
python models/tools/setup_film.py tonys-pizza
cd workspace/tonys-pizza/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py)
- Storyboard: [storyboard.jpg](storyboard.jpg). It is the one Ken approved, before the camera and the cook went wild at his request, so the film is livelier than the pictures.
- Voice recordings: [`vo/`](vo/), one file per line
- Word timings: [`words.json`](film/words.json)
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clip (CMU): 77_02
- Poly Haven: the same list as I Saw That. This was rendered without them, with plain stand-ins, because the downloads were blocked where it was made.

The mix uses no sound files. The tune (an accordion in a fast 6/8), the slams, the spit, the splat, the shot and the falling meatballs are all made in [`mix.py`](film/mix.py).

## Lore

- The shop and its cook are from [I Saw That](../i-saw-that/), where he spits on Eye Witness's dough. Here he is proud of it.
- Shrimp Detective's entrance: in from the side, gun out. Every commercial gets a different one, so this one is used up.
- What lands on the spaghetti: the cook's paper hat.

## Voices

| Line | Who | Words | Voice |
|---|---|---|---|
| `c1` | The cook | Tony's Pizza! | Kokoro, shouted |
| `c2` | The cook | Free spit! With every order! | Kokoro, shouted |
| `c3` | The cook | Extra spit? Just ask! | Kokoro, shouted |
| `c4` | The cook | Floor pizza! Half price! | Kokoro, shouted |
| `c5` | The cook | No! Substitutions! | Kokoro, shouted |
| `s1` | Shrimp Detective | One substitution. | Kokoro, his voice from [voices-kokoro.json](../../voices-kokoro.json) |

The cook is `am_fenrir+am_onyx` at 65 to 35, then [`shout.py`](film/shout.py) turns talking into shouting: a higher and wider melody, more edge, long vowels and a little overload. Shrimp Detective would use his ElevenLabs voice, but its download was blocked where this was made.

## Credits

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The end card has this line. The words on the picture are set in Luckiest Guy (Apache 2.0, [licence](../../licenses/font-luckiestguy-Apache-2.0.txt)). `film/cover-front.png` is the front of the book's [cover](../../manga/cover/), which is all rights reserved like the book. Everything else is in [CREDITS.md](../../CREDITS.md).
