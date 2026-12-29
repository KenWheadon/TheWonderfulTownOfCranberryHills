# Fresh Pasta

Melikoi at seven, on picture day. Before the hat and the coat, before Brine Street, he was a small blue shrimp in a bow tie with one rule: don't stare. Anything he looks at too long turns into spaghetti. The school photographer wants him to look at the camera, and keeps asking until he does. Then he only has to close his eyes and smile, and it works, until the flash goes off.

This is a first draft, not yet published. Watch it here: [fresh-pasta-draft.mp4](fresh-pasta-draft.mp4), 1:26, 768x432.

There is also a comic of it, the bonus story of the Shrimp Detective manga: [fresh-pasta-bonus.pdf](../../manga/fresh-pasta-bonus.pdf).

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
- New in this film: his mother has the same eyes. She turns his school photo into spaghetti near the end.

## Voices

Grown-up Melikoi's line `v1` is ElevenLabs, with his voice from Served Cold (`zYcjlYFOd3taleS0gkk3` in [voices.json](../../voices.json)), model `eleven_v4`, prompt `[wistful, remembering] When I was seven, I had one rule.` Everyone else in the film is new, so they are [Kokoro](../../VOICES.md#record-a-new-line).

| Character | Lines | Kokoro voice | Speed | Pitch |
|---|---|---|---|---|
| Melikoi at seven | `m1`, `m2` | `am_puck` | .82 | +2.5, lift +2 |
| His mom | `o1` to `o4` | `af_nicole` | .85 | |
| The photographer | `p1` to `p4`, `p7` to `p10` (`p8` at .95) | `bm_george` | .85 | |
| The janitor | `j1`, `j2` (`j2` with a .25 s pause) | `am_michael` | .88 | |

The Kokoro take of `v1` (`am_liam`, .86) is in the git history, from before ElevenLabs was connected.

## Credits

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The end card of the draft has this line. Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

| Shot | Name | Seconds | What happens |
|---|---|---|---|
['board', 'cam', 'id', 'm', 'name', 'o', 's', 'set', 'size', 'vo', 'what', 'world']
| S01 | Seven | 4.6 | A bright kitchen, morning. A small blue shrimp in a bow tie at the table, a bowl of cereal. Mom at the counter. "When I was seven, I had one rule." |
| S02 | Picture day | 3.8 | Mom pats his feelers flat. "Picture day. Don't stare at anything." |
| S03 | Looking | 3.4 | He looks at his cereal. "I'm not staring." Beat. "I'm looking." |
| S04 | Glow | 1.8 | His eyes begin to glow. |
| S05 | Cereal | 2.6 | Two beams of spaghetti. The cereal is spaghetti. The milk is spaghetti. The spoon is spaghetti. |
| S06 | Lunch | 3.0 | Mom looks at the bowl of spaghetti. Then at him. "That's lunch, then." |
| S07 | Picture day | 4.2 | The school gym. PICTURE DAY. A photographer behind a big camera. A janitor mops. The boy steps up. "Next." |
| S08 | Look at the camera | 2.6 | "Look at the camera." |
| S09 | Not looking | 2.2 | He looks at the floor. Then the ceiling. Anywhere else. |
| S10 | Up here | 3.6 | "Up here, buddy. At the camera." |
| S11 | The birdie | 3.2 | He holds up a rubber birdie and squeaks it. "Look at the birdie!" |
| S12 | Anywhere else | 1.8 | Squeak. Squeak. He stares hard at the wall. |
| S13 | Look at it | 3.8 | The photographer leans in. "Look at it. Look at it. Look at it!" |
| S14 | He looks | 1.8 | So he looks. Very hard. |
| S15 | The camera | 2.6 | The camera is spaghetti. The tripod is spaghetti. |
| S16 | A rental | 2.6 | The photographer looks down at the pile. "That was a rental." |
| S17 | Mop | 3.0 | The janitor mops it all into his bucket. A new camera is already up. He does not look up. |
| S18 | Close your eyes | 4.2 | The photographer, tired. "Okay. Maybe just close your eyes." |
| S19 | Hold it | 5.2 | Through the lens, all one shot: he shuts his eyes and smiles. It works. "Perfect. Hold it." Then FLASH. His eyes pop open. They glow. |
| S20 | The photographer | 3.0 | The photographer is spaghetti. His beret lands on top. The camera is fine. |
| S21 | Lunch break | 7.6 | The janitor, by his bucket, has a fork. He tries it. "Mmm. Oh, that's good." He nods. Then he thinks about it. "Tastes like fettuccine. On rice." |
| S22 | The fridge | 2.6 | That night, the picture is on the fridge. Eyes wide open. Glowing. |
| S23 | Lovely | 3.4 | Mom looks at it for a long time. "Oh. It's lovely." Her eyes begin to glow. |
| S24 | Fridge pasta | 2.0 | The photo is spaghetti. It slides down the fridge. |
| S25 | Just looking | 2.8 | She does not look away. "I was just looking." |
| S26 | Fresh Pasta | 5.0 | The title, written in spaghetti on a checked tablecloth. |
