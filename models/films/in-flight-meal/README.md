# In-Flight Meal

Sushi Man flies to work, runs into an airliner because both of them are too polite, and saves everybody on board by throwing sushi into their mouths. They all turn into birds. Three of them are birds that cannot fly, so he turns those three into one giant whale and leads it out to sea with a piece of salmon.

**Needs more work, not approved by Ken.** What this cut is and how to carry on: [HANDOFF.md](HANDOFF.md).

Not published. Watch the light preview here: [in-flight-meal-preview.mp4](in-flight-meal-preview.mp4), 1:38 with the end card, 640x360. This is the second cut. The full version has not been rendered.

## Set it up

```
python models/tools/setup_film.py in-flight-meal
cd workspace/in-flight-meal/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py), one function per shot in [`scenes.py`](film/scenes.py)
- Script: [SCRIPT.md](SCRIPT.md)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line, made by [`voices.py`](film/voices.py)
- Word timings for lip sync: [`words.json`](film/words.json)
- Notes from the build: [`film/README.md`](film/README.md)
- The sky, the painted clouds, the town from above, the sea, the airliner and its cabin: [`air.py`](film/air.py)
- The hen, the penguin, the ostrich and the whale: [`birds.py`](film/birds.py)
- Motion capture clips (CMU), only so that the shared cast code loads: 17_08, 77_02, 80_02
- No Poly Haven assets, and no recorded sound effects: [`mix.py`](film/mix.py) makes every sound and all the music

## Voices

All of them are Kokoro voices for now. Sushi Man's usual ElevenLabs voice, Taro, can be put back with [`record_line.py`](../../tools/record_line.py).

| Character | Lines | Voice | Speed | Pitch |
|---|---|---|---|---|
| Sushi Man | `s1` to `s13`, no `s8`. `s2`, `s6`, `s10` and `s11` are a little faster | `am_echo` | 0.85 | 0 |
| The captain, later a duck | `c1` to `c4` | `bm_george+am_michael` | 0.92 | -1.5 |
| The flight attendant, later an ostrich | `a1` to `a4` | `af_heart+bf_emma` | 0.95 | 0 |
| The businessman, later a hen, later part of a whale | `b1` to `b8` | `am_michael+am_puck` | 0.83 | 1 |
| Granny | `n1`, used twice | `am_echo+am_santa` | 0.78 | 2 |
| The trucker, later a penguin, later part of a whale | `t1` | `am_liam+am_santa` | 0.84 | 1 |

## Credits

On the end card:

- People: MakeHuman (CC0). Ducks and gull: maxliebscher, animaJS (MIT). Voices: Kokoro.
- Everything else was made in code, in Blender.

Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

38 shots, 95 seconds, and an end card of 3 seconds.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | Flying to work? | 3.6 | Morning. Granny waters her flowers, forty floors up. Sushi Man comes by, flapping his regular human arms. "Flying to work?" "No." |
| S02 | Never late | 2.85 | High over Cranberry Hills. "Nine o'clock. Never late." The title. |
| S03 | Chicken, or fish? | 3.25 | Cranberry Air, breakfast. "Chicken, or fish?" "Chicken." The trucker next to him is asleep, and will stay that way. |
| S04 | Excuse me | 3.0 | An airliner, straight ahead. He goes left. It goes left. He goes right. It goes right. |
| S05 | After you | 1.5 | The captain is a polite man. "After you." |
| S06 | No, after you | 1.65 | So is Sushi Man. "After you." |
| S07 | Both | 2.1 | A pause. Then both of them go. BOOM. |
| S08 | Traffic | 3.05 | The smoke clears. He is covered in soot, with his hair smoking, and still flapping. "Traffic." |
| S09 | We have begun our descent | 4.45 | The sky is full of passengers. The captain still has his microphone. "Ladies and gentlemen. We have begun our descent." |
| S10 | Still chicken | 3.5 | Service goes on. "Chicken, or fish?" "Still chicken." |
| S11 | We only have fish | 2.8 | Sushi Man drops into the picture with a fan of sushi in each hand. "We only have fish." |
| S12 | Service | 0.95 | He throws the lot. |
| S13 | The captain has the fish | 2.5 | One goes in. Gulp. Poof. The captain is a duck in a captain's cap. |
| S14 | Poof, poof, poof | 2.45 | The gym guy, the foodie and Nana: a yellow duck, a gull and a black duck. |
| S15 | Cruising altitude | 3.35 | The passengers form up. "We have now reached our cruising altitude." |
| S16 | Three more | 2.5 | The last three get theirs too. Poof. A hen, an ostrich, a penguin. They keep falling. |
| S17 | One chicken | 3.15 | The ostrich looks at the hen. "One chicken." The hen looks at itself. "Thank you." |
| S18 | You are birds | 2.55 | Sushi Man comes alongside. "You are birds. Fly." |
| S19 | I just run | 2.65 | "I'm a chicken." "I just run." She does. It does not help. The penguin snores. |
| S20 | How do you do it? | 1.55 | The hen flaps as hard as it can, and watches how he does it. "How do you do it?" |
| S21 | Do what? | 1.5 | Flapping. "Do what?" |
| S22 | Got you | 1.35 | He grabs all three. It takes both arms. |
| S22B | No hands | 2.3 | His face. He looks at one arm, which is full of ostrich. He looks at the other arm, which is full of penguin. He looks at us. He drops out of the picture. |
| S23 | Down | 1.5 | The city gets bigger. |
| S24 | Family size | 2.35 | He lets go, and takes out a roll the size of a car tyre. "Family size." |
| S25 | One bite each | 1.6 | Three beaks, one roll. POOF. |
| S26 | This is not better | 2.9 | Out of the smoke comes one giant whale, with a napkin, a sleep mask and a little red hat. "This is not better." |
| S27 | Table service | 2.1 | Sushi Man stands on its nose with a piece of salmon on a chopstick, and turns to the big eye next to him. "Chicken, or fish?" |
| S27B | I'll have the fish | 2.75 | The whale looks at the salmon. "Fine. I'll have the fish." |
| S28 | Follow the salmon | 2.5 | The whale swims after it, between the towers, wherever he points it. |
| S29 | Flying to work? | 2.0 | Granny is still watering her flowers. He comes by again, on a whale. "Flying to work?" |
| S29B | Carpool | 1.75 | He has three passengers. "Carpool." |
| S30 | Out to sea | 2.1 | Over the beach he flicks the salmon far out to sea. The whale goes after it. |
| S31 | Splash | 2.2 | Splash. |
| S32 | We have landed | 3.45 | Calm water. The flock sits on the whale. "We have landed. Please remain seated." |
| S33 | You can fly? | 2.15 | The whale looks up at him, flapping there. "Wait. You can fly?" |
| S34 | Just a sushi man | 3.45 | "Of course not. I'm just a sushi man." And he flies to work. |
| S35 | Did I miss breakfast? | 3.75 | The whale is alone. One of the three has slept through all of it. The mask slides up. "Did I miss breakfast?" |
