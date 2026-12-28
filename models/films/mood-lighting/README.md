# Mood Lighting

Fat Rat and Disco Toad want to light one candle and read a lovely book. All they need is a matchbook. A lighter will not do, and neither will the fire department: it has to be a matchbook, for the ambiance.

Not on the playlist yet. Watch it here: [mood-lighting.mp4](mood-lighting.mp4), 1:35, 1280x720.

## Set it up

```
python models/tools/setup_film.py mood-lighting
cd workspace/mood-lighting/film
python film.py board --shot S01
```

To make the whole film, run `./chunk.sh` (every picture, a few hours on four cores) and then `./join.sh` (cut, title, end card, sound).

- Code: [`film/`](film/), shots in [`shots.py`](film/shots.py), the order and length of each cut in [`edit.py`](film/edit.py)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line. `r10` and `p1` were cut from the film
- Word timings for lip sync: [`words.json`](film/words.json)
- Notes from the build: [`film/README.md`](film/README.md)
- New here: Disco Toad in [`toad.py`](film/toad.py), Fat Rat in [`rat.py`](film/rat.py), and the reading room at night, the hotel and its lobby, the disco light, the matchbooks and the hotel clerk in [`sets2.py`](film/sets2.py)
- Motion capture clips (CMU): 07_01, 77_02, 88_06, 104_56
- No recorded sound effects: [`mix.py`](film/mix.py) makes every sound and all the music

## Voices

All recorded [with Kokoro](../../VOICES.md#record-a-new-line), by [`record.py`](film/record.py).

| Character | Lines | Name in `voices-kokoro.json` |
|---|---|---|
| Fat Rat | `r1` to `r10` | Fat Rat |
| Disco Toad | `t1` to `t7` | Disco Toad |
| Hotel clerk | `h1` to `h3` | Hotel clerk |
| Man with the lighter | `o1` | Office man |
| Nana | `n1` | Nana |
| Fire Chief | `c1` to `c4` | Fire Chief |
| Kevin | `k1` | Kevin |
| Police officer | `p1` | City cop |

The snail never says a word.

## Credits

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The end card has this line. Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

30 cuts, 95 seconds with the end card.

| Cut | Name | Seconds | What happens |
|---|---|---|---|
| 1 | A lovely book | 3.1 | Fat Rat and Disco Toad in their armchairs. "Tonight, I read a lovely book." |
| 2 | By candlelight | 2.5 | "By candlelight." |
| 3 | No matchbooks | 3.2 | "We are out of matchbooks." |
| 4 | So dark | 3.0 | "And it's so dark in here." Disco Toad is the only light. |
| 5 | Do you have a matchbook? | 4.8 | Out on the street they ask a man. Title. |
| 6 | A lighter | 1.6 | "I have a lighter." |
| 7 | Click | 2.7 | WHOOMPH. |
| 8 | No ambiance | 2.4 | Fat Rat, smoking: "No ambiance." |
| 9 | A blowtorch | 4.0 | "Is that a matchbook?" "It's a blowtorch, dear." |
| 10 | FWOOSH | 2.9 | The blowtorch finds Disco Toad. He leaves. |
| 11 | So close | 2.1 | "So close." |
| 12 | Anything | 4.4 | "You want something lit? We'll light ANYTHING on fire!" |
| 13 | The crew goes off | 3.4 | Hydrants, hoses, the whole street. |
| 14 | Kevin | 2.5 | The Chief lights Kevin. |
| 15 | Thanks, Chief | 2.0 | "Thanks, Chief!" |
| 16 | For the ambiance | 4.2 | "We need a matchbook. For the ambiance." |
| 17 | Dangerous | 5.3 | "Matches? Sir. Those are dangerous." Said in front of a man on fire. |
| 18 | Hotel | 2.3 | "Hotel." |
| 19 | The bowl | 2.2 | A bowl of matchbooks, for guests. A choir. |
| 20 | Matchbooks | 2.6 | "Matchbooks." |
| 21 | For guests | 4.0 | "Matchbooks are for guests." "Then we are guests." |
| 22 | The grab | 3.5 | "Wonderful. That's four hundred dollars." Fat Rat takes one. |
| 23 | The call | 3.5 | "Hello, police? They took the ambiance." |
| 24 | Run | 2.4 | They have one matchbook. They run. |
| 25 | Behind them | 2.2 | The police, and the clerk, who is calm and very fast. |
| 26 | Also the fire department | 2.8 | Which wants to help. |
| 27 | The snail | 2.3 | Past the snail, who has all the others. |
| 28 | One match | 2.5 | Silence. One match, one candle. |
| 29 | Ambiance | 2.3 | "Ambiance." |
| 30 | Chapter one | 5.0 | "Chapter one. Nobody paid for the hotel." "Ooh. A mystery." |
