# I Don't Know

Juggernaut is a chinchilla. Shrimp Detective shoots her for standing in his sun, but her fur is so dense that the spaghetti never gets anywhere near her. So she goes to jail, and walks out again whenever nobody is looking. How did she do that? She doesn't know. She knows.

Not on the playlist yet. This is the first finished cut. Watch it here: [i-dont-know.mp4](i-dont-know.mp4), 2:07, 960x540.

## Set it up

```
python models/tools/setup_film.py i-dont-know
cd workspace/i-dont-know/film
python film.py board --shot S01
```

- Code: [`film/`](film/). The shot list is [`shots.py`](film/shots.py), the place and who lives in it [`place.py`](film/place.py), hands, seats, things in the air [`acting.py`](film/acting.py)
- Script: [SCRIPT.md](SCRIPT.md)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line. Shrimp Detective's whole recording is in `vo/master`
- Juggernaut herself: [`jugg.py`](film/jugg.py). [`hearlines.py`](film/hearlines.py) has two speech recognisers listen to every line, [`hearmix.py`](film/hearmix.py) to the finished sound
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clip (CMU): 77_02
- No Poly Haven assets and no recorded sound effects: the set is made in code, and [`mix.py`](film/mix.py) makes every sound and all the music

## Voices

| Character | Lines | Voice |
|---|---|---|
| Juggernaut | `j_*` | Kokoro, `af_river` .6 and `af_heart` .4, slow, two semitones down |
| Shrimp Detective | `s_*` | ElevenLabs, Vane, his voice from all the films, cut from one recording (`vo/master`) |
| The first officer | `o_*` | Kokoro `am_eric` |
| The second officer | `c_*` | Kokoro, half `af_sky`, half `bf_lily` |
| The third officer | `t_*` | Kokoro, half `am_liam`, half `am_michael` |
| The big officer | `b_*` | Kokoro, half `am_onyx`, half `bm_lewis` |
| The burglar | `r_*` | Kokoro `am_puck` |

## Credits

On the last card:

- Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.
- People: MakeHuman (CC0). Animals: maxliebscher, animaJS (MIT).

Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

39 shots.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | His sun | 3.0 | A nice morning. Shrimp Detective has found a patch of sun and is standing in it. Then something very large arrives, and there is no sun. |
| S02 | Juggernaut | 3.8 | "Juggernaut. You're standing in my sun." |
| S03 | Have it back | 2.6 | She thinks about it. "You can have it back." She does not move. |
| S04 | That's theft | 2.3 | "That's theft." He has his revolver out before the F. BANG. |
| S05 | Oh, good | 5.1 | A piece of her turns into spaghetti. Under it there is more of her. "Oh, good. Lunch." She eats it. |
| S06 | Five more | 3.0 | BANG. BANG. BANG. BANG. BANG. Click. Click. |
| S07 | Six patches | 3.3 | Six holes, six patches of spaghetti. She looks at them. Then she does what any wet dog does. |
| S08 | Resisting | 4.9 | There is not a mark on her. There is a good deal on him. "Your fur is resisting arrest." "It does that." |
| S09 | She knows the way | 2.7 | He arrests her. "I know the way there." She does. He has trouble keeping up. |
| S10 | That's my hat | 6.2 | The police station. "Juggernaut. Again." They have to search her. It takes a while, and most of an arm. "Hey. That's my hat." |
| S11 | Clang | 2.6 | CLANG. A burglar is already in there, working on the lock with a hairpin. He has been at it since Tuesday. |
| S12 | A good day | 4.0 | The sign says DAYS SINCE THE LAST ESCAPE: 0. He changes it to 1. It has been that kind of morning. Creeeak. |
| S13 | How'd you do that? | 3.4 | There is a hole in the bars, and it has ears. Juggernaut is having a donut. "How'd you do that?" The burglar is nearly there. |
| S14 | I don't know | 3.9 | She chews. She looks left. She looks right. "I don't know." |
| S15 | Hours | 1.7 | DAYS was optimistic. |
| S16 | Nobody look away | 5.2 | New bars, twice as thick. This time everybody watches. "Nobody look away." "Right." "Got it." "Not once." They are all looking at him. |
| S17 | It's a bow | 2.9 | The bars have been tied in a bow. "How'd you do that?" She is on her second donut. |
| S18 | Is it? | 3.7 | "I don't know." "It's a bow." She looks at it. It is a very good bow. |
| S19 | I never blink | 2.9 | So they send for a professional. "I never blink." |
| S20 | He does not blink | 1.2 | His eyes. |
| S21 | She does not either | 1.2 | Her eyes. |
| S22 | Four hours | 1.9 | Four hours go by. One officer nods off. |
| S23 | That plant | 2.6 | "Is that plant loitering?" |
| S24 | How long? | 5.4 | He is not going to look. He is not going to look. "How long has it been there?" "All day." |
| S25 | All day | 2.8 | He looks. BANG. No more plant. Behind him: creak, clang, squeak, squeak, squeak. |
| S26 | The bars | 1.5 | He turns back. There are the bars. There is Juggernaut. |
| S27 | Still there | 2.3 | "Good. Still there." |
| S28 | A birdcage | 4.5 | From further away it is a birdcage, and he is in it. "How'd you do that?!" "I don't know." She has a donut. |
| S29 | We have it on tape | 2.1 | "We have it on tape." |
| S30 | Exhibit A | 3.0 | The tape. Four police officers look at each other. Behind them, Juggernaut opens the bars like a pair of curtains. |
| S31 | Exhibit B | 3.4 | She ties them in a bow. She stands back and straightens it. Then she looks up, at the camera. |
| S32 | Everybody looks | 3.6 | Nobody says anything. Slowly, everybody turns to look at her. "How'd you do that?" |
| S33 | She has a closer look | 5.6 | She leans in. She watches herself do it. She thinks about it for a long time. "I don't know." |
| S34 | Even she doesn't know | 2.6 | "Even she doesn't know." They have to accept that. |
| S35 | He did it | 2.4 | Click. After all this time. "I did it!" |
| S36 | How it is done | 2.9 | "How'd you do that?" He is so proud. "With a hairpin!" |
| S37 | Clang again | 1.8 | CLANG. There is still no front on the cell. |
| S38 | Next time | 5.0 | Juggernaut finishes the last donut. She does not look at him. "Next time... you don't know." |
| S39 | I Don't Know | 3.4 | The title. |
