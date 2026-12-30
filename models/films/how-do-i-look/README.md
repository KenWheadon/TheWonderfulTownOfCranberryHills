# How Do I Look?

The blind Cyclops needs one clean shirt, and Madame Hem's shop has a runway where the fitting rooms should be. Every time he asks Eye Witness "How do I look?", the question comes out as pastrami and nutmeg, and ruins the outfit.

Not on the playlist yet. This is the first finished cut. Watch it here: [how-do-i-look.mp4](how-do-i-look.mp4), 1:59, 960x540.

## Set it up

```
python models/tools/setup_film.py how-do-i-look
cd workspace/how-do-i-look/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py)
- Script: [SCRIPT.md](SCRIPT.md)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line. `vo/master` has Eye Witness's nine lines as one recording, cut by [`cutvo.py`](film/cutvo.py)
- Word timings for lip sync: [`words.json`](film/words.json)
- Notes from the build: [`film/README.md`](film/README.md)
- The shop, its runway, register, receipt, umbrellas and the flood: [`shop.py`](film/shop.py)
- Everything they try on, Madame Hem and the mannequin: [`wear.py`](film/wear.py)
- Motion capture clips (CMU): 77_02, 104_44, 132_42, 137_24
- No Poly Haven assets: the whole set is made in code
- No recorded sound effects: [`mix.py`](film/mix.py) makes every sound and all the music

## Voices

| Character | Lines | Voice |
|---|---|---|
| Eye Witness | `w1` to `w9` | ElevenLabs, Timmy, `mrQhZWGbb2k9qWJb5qeA` |
| Madame Hem | `h1` to `h3` | Kokoro, half `bf_isabella`, half `bf_emma`, a little lower |
| Blind Cyclops | | None. His lines are subtitles in brackets, and a bassoon plays along |

## Credits

On the end card:

- Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.
- People: MakeHuman (CC0). Animals: maxliebscher, animaJS (MIT).

Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

37 shots.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | Madame Hem's | 4.2 | A quiet clothes shop with a runway where the fitting rooms should be. TRY IT ON. WALK IT OUT. A snail is already walking out in something, very slowly. The blind Cyclops taps his way in. |
| S02 | One clean shirt | 4.4 | The blind Cyclops has pastrami down his front. All he wants is one clean shirt. He asks nicely. Then he takes a breath. |
| S03 | Pastrami. And nutmeg | 2.8 | What comes out is pastrami. And nutmeg. It goes past Madame Hem and lands on a clean shirt. |
| S04 | You stain it, you buy it | 3.0 | Madame Hem has rules. "You stain it, you buy it." DING. |
| S05 | I saw that | 2.0 | Next in line: Eye Witness. He has one shirt to buy, and he has seen everything. "I saw that." |
| S06 | That's my eye | 4.4 | The Cyclops feels for the voice and finds a face. It is mostly eye. Squeak, squeak. "That's my eye." |
| S07 | How do I look? | 3.4 | A blind man who needs a shirt has met a man who is all eye. He is so happy. He takes a breath. |
| S08 | A quick thinker | 2.0 | Eye Witness holds up his clean shirt just in time. It was a clean shirt. DING. |
| S09 | Walk it out | 3.0 | There are no fitting rooms. "Try it on. Walk it out." Everybody walks. |
| S10 | Look one | 4.0 | Look one. The curtain, the lights, the music. The Cyclops walks like he was born up there. He goes round the snail. |
| S11 | He has it | 2.2 | From the side. He cannot see a thing, and he is magnificent. |
| S12 | It's beautiful | 3.0 | At the end of the runway, Eye Witness opens up completely. "It's... beautiful." |
| S13 | And how do I look? | 3.6 | He strikes a pose, and has to ask. So he tells the whole front row about it. |
| S14 | It was beautiful | 2.8 | A moment ago it was a white jacket. Eye Witness only says what he saw. "It was beautiful." DING. |
| S15 | DING | 1.4 | The register keeps count. The receipt goes over the edge of the counter. |
| S16 | Look two | 2.0 | Look two: florals. He asks. DING. |
| S17 | Look three | 2.0 | Look three: country. Eye Witness has got into it now. DING. |
| S18 | Look four | 3.0 | Look four: evening. Nobody says a word. For nearly a second. DING. |
| S19 | DING. DING. DING. | 1.5 | The receipt has reached the floor. |
| S20 | Cover the mouth | 2.8 | Eye Witness has seen the problem. He has an idea, and it is a turtleneck. "Cover the mouth." |
| S21 | Look five | 2.6 | Look five: turtlenecks. His covers the mouth. The other one covers the whole head, because it is all eye. |
| S22 | Neither of them can see | 3.0 | Two men who cannot see walk side by side, in step, beautifully. |
| S23 | The end of the runway | 2.8 | The runway ends. They do not. CRASH. |
| S24 | I saw nothing | 2.8 | Eye Witness comes up. For the first time in his life he has nothing to report. "I saw... nothing." |
| S25 | The question | 4.8 | The Cyclops still has to know. This time it has nowhere to go. Eye Witness pulls his collar down and sees it. |
| S26 | The front row | 2.2 | The front row, wearing it. Nobody moves. The goat tries some. DING. DING. DING. |
| S27 | Look six | 3.8 | Look six: they are ready for him now. So is the front row. |
| S28 | The test | 3.6 | He asks. Eye Witness opens his umbrella. Everything bounces off. |
| S29 | No stains | 4.2 | He looks. He looks again. "No stains. I see no stains!" He has never been this happy, and pushes his goggles up to see it better. |
| S30 | One last thing | 3.8 | One last thing comes down, slowly. "Oh no. Nutmeg." |
| S31 | Not the eye | 2.6 | All of it, in the eye. |
| S32 | That good? | 3.0 | The Cyclops hears a sniff, and is deeply touched. |
| S33 | One tear | 3.8 | One tear. It is a large eye. The front row looks up at its umbrellas, and then at the tear. |
| S34 | Walk it out | 2.6 | The snail, who has been walking out since this morning, is out. With the suit. |
| S35 | One clean shirt | 5.6 | Quiet. Dripping. The flood has washed the old shirt under his raincoat, and it is spotless. "I see... a clean shirt." It is the one he came in with. |
| S36 | You flood it, you buy it | 3.4 | Madame Hem, dripping, looks round her shop. "You flood it, you buy it." DING, under water. |
| S37 | He is going to answer | 3.2 | The Cyclops is a polite man. He takes a breath to answer. Every umbrella in the shop goes up. Black. |
