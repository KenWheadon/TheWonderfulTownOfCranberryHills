# Fresh Pasta

Melikoi at seven, on picture day. Before the hat and the coat, before Brine Street, he was a small blue shrimp in a bow tie who could not look at anything for long without it turning into spaghetti: his cereal, the school photographer's camera, the rubber birdie, and then the photographer.

This is a first draft, not yet published. Watch it here: [fresh-pasta-draft.mp4](fresh-pasta-draft.mp4), 1:16, 768x432.

## Set it up

```
python models/tools/setup_film.py fresh-pasta
cd workspace/fresh-pasta/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line
- Word timings for lip sync: [`words.json`](film/words.json)
- Notes from the build: [`film/README.md`](film/README.md)
- The new people, the kitchen, the gym and their props: [`pasta.py`](film/pasta.py)
- Motion capture clips (CMU): 16_15, 37_01, 77_02, 88_06
- Poly Haven: the same list as Noise Complaint. This draft was rendered without them: the wood, concrete and sky are plain stand-ins, because the downloads were blocked where it was made. A render with the downloads in place will look richer.

The mix uses no sound files. Every sound is made in [`mix.py`](film/mix.py): birds and room tone, the beams, wet pasta, the birdie's squeak, the flash, the janitor's fork, and a short plucked tune in C major.

## Lore

- Melikoi is the raw blue shrimp from Served Cold (ep. 49). Here he is seven, years before he meets Detective Shrimp, so there is no hat, coat or revolver.
- His eye beams work as they do in Served Cold: they glow, then two beams, then spaghetti.
- New in this film: his mother has the same eyes. She turns his school photo into spaghetti in the last shot.

## Voices

Recorded [with Kokoro](../../VOICES.md#record-a-new-line).

| Character | Lines | Kokoro voice | Speed | Pitch |
|---|---|---|---|---|
| Melikoi, grown up, telling the story | `v1` | `am_liam` | .72 | |
| Melikoi at seven | `m1`, `m2` | `am_puck` | .90 | +5 |
| His mom | `o1` to `o4` | `af_nicole` | .85 | |
| The photographer | `p1` to `p6` | `bm_george` | .85 | |

The janitor does not speak.

## Credits

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The end card of the draft has this line. Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

| Shot | Name | Seconds | What happens |
|---|---|---|---|
['board', 'cam', 'id', 'm', 'name', 'o', 's', 'set', 'size', 'vo', 'what', 'world']
| S01 | Seven | 6.9 | A bright kitchen, morning. A small blue shrimp in a bow tie at the table, a bowl of cereal. Mom at the counter. "I was seven. Every morning was early. Like... morning." |
| S02 | Picture day | 3.8 | Mom pats his feelers flat. "Picture day. Don't stare at anything." |
| S03 | Looking | 3.4 | He looks at his cereal. "I'm not staring." Beat. "I'm looking." |
| S04 | Glow | 1.8 | His eyes begin to glow. |
| S05 | Cereal | 2.6 | Two beams of spaghetti. The cereal is spaghetti. The milk is spaghetti. The spoon is spaghetti. |
| S06 | Lunch | 3.0 | Mom looks at the bowl of spaghetti. Then at him. "That's lunch, then." |
| S07 | Picture day | 4.2 | The school gym. PICTURE DAY. A photographer behind a big camera. A janitor mops. The boy steps up. "Next." |
| S08 | Look at the camera | 2.6 | "Look at the camera." |
| S09 | He looks | 1.8 | He looks at the camera. Very hard. |
| S10 | The camera | 2.6 | The camera is spaghetti. The tripod is spaghetti. |
| S11 | Hm | 2.0 | The photographer looks down at the pile. "Hm." |
| S12 | The birdie | 3.2 | A new camera. He holds up a rubber birdie and squeaks it. "Look at the birdie." |
| S13 | The birdie, too | 2.2 | The birdie is spaghetti. He is still holding the stick. No he is not. |
| S14 | Mop | 3.0 | The janitor mops it all into his bucket. He does not look up. |
| S15 | Look at me | 2.6 | The photographer leans in. "Just look at me." |
| S16 | He looks at him | 1.6 | So he does. |
| S17 | The photographer | 3.0 | The photographer is spaghetti. His beret lands on top. |
| S18 | Close your eyes | 3.6 | The pile speaks. "Good. Now close your eyes." |
| S19 | Click | 2.8 | Through the lens: he shuts his eyes, he smiles. Flash. |
| S20 | Lunch break | 3.4 | The janitor, by his bucket, has a fork. He tries it. He nods. |
| S21 | The fridge | 2.6 | That night, the picture is on the fridge. Eyes shut. Big smile. |
| S22 | Lovely | 3.4 | Mom looks at it for a long time. "Oh. It's lovely." Her eyes begin to glow. |
| S23 | Fridge pasta | 2.0 | The photo is spaghetti. It slides down the fridge. |
| S24 | Just looking | 2.8 | She does not look away. "I was just looking." |
| S25 | Fresh Pasta | 5.0 | The title, written in spaghetti on a checked tablecloth. |
