# Final Form, the episode

Mr. Finley has to file Form 9 by five o'clock, or the fire department puts him out. Box 1 asks: "What are you?" Meanwhile Dry Eye Eel carries the Tracksuit Crab to the Bureau of Forms in a bucket.

A 15-minute episode, published in four parts: [35. The Form - Part 1](https://www.youtube.com/watch?v=GQ7wHO9lm5s&list=PLNmQumVO6xuE), [36. The Form - Part 2](https://www.youtube.com/watch?v=ivwEUxm705k&list=PLNmQumVO6xuE), [37. The Form - Part 3](https://www.youtube.com/watch?v=SicVx_2BZzQ&list=PLNmQumVO6xuE), [38. The Form - Part 4](https://www.youtube.com/watch?v=UAnDxj-4k0E&list=PLNmQumVO6xuE) in the [wiki](../../../wiki/README.md).

- The script: [SCRIPT.md](SCRIPT.md)
- Storyboard, one picture every 11 seconds from the finished film: [storyboard.jpg](storyboard.jpg)
- Every line with its speaker and speed: [`film/voices.py`](film/voices.py)
- Voice recordings: [`vo/`](vo/), one file per line, with words and lengths in [`lines.json`](vo/lines.json)
- Pictures of the shared sets, characters and props: [`stills/`](stills/)
- When each line starts in each finished scene: [`timing/`](timing/)
- Not to be confused with [Final Form, the short](../on-fire/), in which Mr. Finley catches fire.

## Set up one part

The episode was built in parts, each with its own code. Set up one at a time:

```
python models/tools/setup_avatar_film.py final-form --group 5
```

The tool prints the commands for one test picture. Sets, characters and props that all parts share are in [`film/kit/`](film/kit/). How these films work is in the [avatar film guide](../../AVATAR-FILMS.md).

| `--group` | Scenes | Seconds |
|---|---|---|
| 1 | `c0` cold open, `titles`, `b3` Mr. Finley's public service announcement | 80, 20, 25 |
| 2 | `s1` the office, `s2` the closed burger place, `b1` burger ad | 45, 65, 25 |
| 3 | `s3` the Bureau of Forms, `s4` Window One, `s7b` "That's enough!" | 70, 45, 15 |
| 4 | `s5` the subway, `s6` the crab house, `b2` Gummy Boogers ad, `s13a` the crabs' dinner | 45, 40, 25, 10 |
| 5 | `s7a` Window Two, `s9` the mould opens, `s11` the jaws | 50, 50, 45 |
| 6 | `s8` the gnomes, `s10` the steps | 45, 60 |
| 7 | `s12` Box 1, `s13b` everyone goes home | 75, 30 |
| tag | `tag` the pizza shop | 35 |

## The shared kit

Each file explains itself at the top.

| File | What |
|---|---|
| `kit/bureau.py` | The Bureau of Forms: lobby with Window One, basement with two hatches, marble steps outside, clocks, NOW SERVING sign, Form 9 and the torn strip |
| `kit/cast2.py` | Sewer Man, the clerk (Bean Can Woman), gnomes, the notary (Spaghetti Hands), the news anchor |
| `kit/bear.py` | The crab as a puddle in a bucket and as a six-foot gummy bear, the mould, fryer tongs, the lint, the eel's second jaws |
| `kit/crew.py` | Firefighters, clipboard, hose, fire engine |

Three rules kept the parts together. In the kit, `k` always means how far something is open. A set remembers its state between shots, so set everything in every shot. Sets stand far apart in one world: `at('lobby', x, y, z)` gives the world point.

## Join the parts

Every part delivers its scenes to `share/clips/` in its workspace:

- `s9.mp4`: picture only, 1280x720, 24 pictures a second
- `s9.json`: when each recorded line starts, such as `{"lines": [["s9_01", 3.25]]}`
- `s9_sfx.wav`: effects and room sound, 48 kHz stereo, exactly as long as the picture, no speech and no music

The scripts that write these are `finish.py` and `sfx.py` (group 1), `deliver.sh` and `gsfx.py` (2), `fin.py` and `sfx3.py` (3), `g4deliver.py` and `g4sfx.py` (4), `enc.sh` (5), `post.py`, `tag_post.py` and `deliver.sh` (6 and tag), `g7fin.py` and `g7audio.py` (7).

Put all clips in the `share/clips/` of one workspace, then:

```
v/bin/python assemble.py out.mp4            # or some scenes: assemble.py out.mp4 s7a,s9
```

`assemble.py` plays the music, places the lines, turns the rest down under speech and levels the whole. A missing clip becomes a grey card, so you can listen to the episode long before it is finished.
