# Dennis, Attorney at Law, a commercial

Twenty seconds of local television. Dennis is a moth and a defense lawyer, and he has one method: he eats the evidence. A ski mask, a crowbar and the getaway car, before and after, and he gets rounder every time. Then he takes a bite out of the wrong trench coat.

The third of the commercials for the businesses that advertise in Shrimp Detective Volume 1, after [Tony's Pizza](../tonys-pizza/) and [Rug Exchange](../rug-exchange/). Ken approved it for the repository on Dec 29, 2026. How to make the next one: [the commercial guide](../../../COMMERCIAL-GUIDE.md).

Watch it here: [dennis-commercial.mp4](dennis-commercial.mp4), 0:20, 1280x720. It is not published yet.

## Set it up

```
python models/tools/setup_film.py dennis-attorney-at-law
cd workspace/dennis-attorney-at-law/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py)
- Storyboard: [storyboard.jpg](storyboard.jpg), the one Ken approved. In the film the bite has no words on it, and the camera stands still for Shrimp Detective's line.
- Voice recordings: [`vo/`](vo/), one file per line
- Word timings: [`words.json`](film/words.json)
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clips (CMU): 77_02 for standing, 16_15 for the walk past
- Poly Haven: the same list as I Saw That

The mix uses no sound files. The organ jingle, the chomps, the ripping cloth, the shot and the falling meatballs are all made in [`mix.py`](film/mix.py).

## Lore

- Dennis ate Exhibits A through D in [Rug Court](../rug-court/). Here that is what he sells. This time the exhibits are his clients' and not rugs.
- The courtroom is the one from [No Standing](../no-standing/).
- Shrimp Detective's entrance is new, and it is Ken's idea: he is only walking past in the background. Dennis calls him a nosy detective and bites his trench coat.
- "Ruining a thread count this high? That's a crime." is his last line. Ken asked for a line about the thread count.
- What lands on the spaghetti: the card that says EXHIBIT D.

## Voices

| Line | Who | Words | Voice |
|---|---|---|---|
| `d1` | Dennis | Did you do it? | Kokoro, pushed like a TV ad |
| `d2` | Dennis | Can they prove it? | Kokoro, whispered |
| `d3` | Dennis | No evidence? I ate it! | Kokoro, pushed |
| `d5` | Dennis | Nosy detective? | Kokoro, pushed |
| `s1` | Shrimp Detective | Ruining a thread count this high? That's a crime. | Kokoro, his voice from [voices-kokoro.json](../../voices-kokoro.json) |

Dennis is `af_aoede+af_sky`, three semitones down, his own voice in [voices-kokoro.json](../../voices-kokoro.json). [`dennis_vo.py`](film/dennis_vo.py) records him. Both characters would use their ElevenLabs voices, but the download was blocked where this was made.

## Credits

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The end card has this line. The words on the picture are set in Luckiest Guy (Apache 2.0, [licence](../../licenses/font-luckiestguy-Apache-2.0.txt)). `film/cover-front.png` is the front of the book's [cover](../../manga/cover/), which is all rights reserved like the book. Everything else is in [CREDITS.md](../../CREDITS.md).
