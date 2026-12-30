# In-Flight Meal

Sushi Man flies to work, cannot get past an airliner, and saves everybody on board by throwing sushi into their mouths. They all turn into birds. Three of them are birds that cannot fly, and they grab on to him. So he eats a giant sushi himself, becomes a whale, and carries them down into the sea. "Sushi Man! You can fly?" "Blub."

**Third cut, made from Ken's notes. Not approved yet.** What this cut is and how to carry on: [HANDOFF.md](HANDOFF.md).

Not published. Watch the light preview here: [in-flight-meal-preview.mp4](in-flight-meal-preview.mp4), 1:26 with the end card, 640x360. The full version has not been rendered.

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
- The hen, the penguin, the ostrich and the whale, who can be Sushi Man (`Whale(who='sushi')`): [`birds.py`](film/birds.py)
- Motion capture clips (CMU), only so that the shared cast code loads: 17_08, 77_02, 80_02
- No Poly Haven assets, and no recorded sound effects: [`mix.py`](film/mix.py) makes every sound and all the music

## Voices

All of them are Kokoro voices for now. Sushi Man's usual ElevenLabs voice, Taro, can be put back with [`record_line.py`](../../tools/record_line.py).

| Character | Lines | Voice | Speed | Pitch |
|---|---|---|---|---|
| Sushi Man, later a whale | `s2` to `s7`, `s9`, `s14` | `am_echo` | 0.85; `s2` 1.02, `s5` 0.92, `s6` 0.90, `s14` 0.80 | 0 |
| The captain, later a duck | `c2` to `c4` | `bm_george+am_michael` | 0.92 | -1.5 |
| The flight attendant, later an ostrich | `a2` to `a4`, `a9`, `a10` | `af_heart+bf_emma` | 0.95 | 0 |
| The businessman, later a hen | `b1`, `b3` to `b5`, `b9`, `b10` | `am_michael+am_puck` | 0.83 | 1 |
| The trucker, later a penguin | `t10` | `am_liam+am_santa` | 0.84 | 1 |

"Blub." is written "Blubb!" for the voice: "Blub." came back from the speech recogniser as other words. The other recordings in `vo/` belong to the second cut.

## Credits

On the end card:

- People: MakeHuman (CC0). Ducks and gull: maxliebscher, animaJS (MIT). Voices: Kokoro.
- Everything else was made in code, in Blender.

Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

32 shots, 83 seconds, and an end card of 3 seconds.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01A | Flying to work | 2.7 | Morning, high over Cranberry Hills. Sushi Man flies through the air by flapping his regular human arms. Clouds go past. |
| S02 | Never late | 2.85 | High over Cranberry Hills. "Nine o'clock. Never late." The title. |
| S04 | Excuse me | 3.45 | An airliner comes up, straight ahead. He goes left. It goes left. He goes right. It goes right. |
| S06 | After you | 1.65 | He is a polite man. "After you." |
| S07 | Both | 2.1 | A pause. Then both of them go. BOOM. |
| S08 | Traffic | 3.05 | The smoke clears. He is covered in soot, with his hair smoking, and still flapping. "Traffic." |
| S09 | We have begun our descent | 4.45 | The sky is full of passengers. The captain still has his microphone. "Ladies and gentlemen. We have begun our descent." |
| S10 | Chicken, or fish? | 3.15 | In the middle of all this, service goes on. "Chicken, or fish?" "Chicken." It is the first time we hear the question. |
| S11 | Unfortunately | 3.6 | Sushi Man drops into the picture with a fan of sushi in each hand. "Unfortunately, we just have fish." |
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
| S22 | They grab on | 1.35 | The three of them grab on to him, one after the other. There go both his arms. |
| S22B | No hands | 2.3 | His face. He looks at one arm, which is full of ostrich. He looks at the other arm, which is full of penguin. He looks at us. He drops out of the picture. |
| S23 | Down | 1.5 | The city gets bigger. |
| S24 | Family size | 2.35 | They hold on to him. He takes out a roll the size of a car tyre. "Family size." |
| S25 | All of it | 2.65 | He does not hand it out. He eats it himself, in one go, and chews. A thought. POOF. |
| S26 | Sushi Man, a whale | 2.9 | Out of the smoke comes a giant whale with a headband, a topknot, a beard and an apron, flapping its fins the way he flapped his arms. The three land on its back. |
| S28 | The ride | 2.5 | He flies down between the towers with the three on his back. The flock keeps up. |
| S28B | Hold on | 2.1 | On his back. The hen flaps along. The penguin snores. |
| S30 | Out to sea | 2.1 | Over the beach, and down. |
| S31 | Splash | 2.2 | Splash. |
| S32 | We have landed | 3.45 | Calm water. Everybody sits on Sushi Man. "We have landed. Please remain seated." |
| S33 | You can fly? | 3.75 | It dawns on them. "Oh my goodness." "Sushi Man!" All three: "You can fly?" Even the one who is asleep. |
| S34 | Blub | 3.6 | His face. A long look. He blinks. "Blub." |
