# Mess Him Up

Spaghetti Hands wants his wallet back, so he and the frog boss settle it with their fists. His are spaghetti. The Gym Guy happens to walk past and thinks it is the greatest fight he has ever seen, more so with every limp hit.

Not on the playlist yet. This is the first finished cut. Watch it here: [mess-him-up.mp4](mess-him-up.mp4), 1:46, 960x540.

## Set it up

```
python models/tools/setup_film.py mess-him-up
pip install shapely
cd workspace/mess-him-up/film
python film.py board --shot S01
```

`shapely` cuts the frog-shaped hole in the wall. Everything else is what the other films need.

- Code: [`film/`](film/). The shot list, with every pose and every line, is [`shots.py`](film/shots.py)
- What this film added, from the wallet to the glow: [`fight.py`](film/fight.py)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line, cut by [`cutvo.py`](film/cutvo.py) from [`vo/master`](vo/master/)
- [`songcheck.py`](film/songcheck.py) has two speech recognisers listen to each recording, [`hear.py`](film/hear.py) to the finished sound
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clip (CMU): 77_02
- No recorded sound effects: [`mix.py`](film/mix.py) makes every sound and all the music

## Voices

ElevenLabs, model `eleven_v4`, one take each.

| Character | Lines | Voice |
|---|---|---|
| Spaghetti Hands | `h_*` | Charlie, `V1ThYH2bR7pWHIpXpKPj` |
| The frog boss | `b_*` | Gravel Midnight, `M5E055lOUxMi0kJpGyE9` |
| The Gym Guy | `g_*` | Knox, `cgLpYGyXZhkyalKZ0xeZ` |

| Line | What was typed |
|---|---|
| `h_wallet` | [dignified, wounded, stern] Give me back my wallet. |
| `h_fine` | [long hesitation, resigned, quiet] ...Fine. |
| `h_piano` | [matter-of-fact, dignified] Nobody. I play the piano. |
| `h_yes` | [proud, pleased to be recognised] Yes. |
| `h_no` | [deadpan, flat] No. |
| `h_please` | [courteous, formal] Please. |
| `b_fists` | [very polite, calm, gravelly] Certainly. We fight for it. With our fists. |
| `b_dry` | [mildly disappointed, polite, dry] This is dry clean only. |
| `b_time` | [patient, kind, unbothered] Take your time. |
| `b_chopin` | [curious, polite, listening closely] Is this... Chopin? |
| `b_know` | [quietly, politely curious, deadpan] Do you know him? |
| `b_shall` | [very polite, calm] Shall we continue? |
| `b_seven` | [polite correction, completely deadpan] It was seven. |
| `g_wait` | [stops dead, hopeful, breathless] Wait. Is that a fight? |
| `g_fight` | [ecstatic, shouting] Oh YEAH! FIGHT! |
| `g_felt` | [shouting, amazed, hyped] OHHHH! He FELT that! |
| `g_mess` | [shouting, wildly excited] Mess him UP, man! YEAH! Mess him UP! |
| `g_taught` | [screaming, voice cracking with awe] WHO TAUGHT HIM THAT?! |
| `g_right` | [screaming, hysterical joy] YOU GOT HIM RIGHT WHERE YOU WANT HIM! |
| `g_pain` | [screaming, completely unhinged] SHOW PAIN! YEAH! SHOW HIM THE PAIN! |
| `g_roar` | [roaring at the top of his lungs, each word slower and bigger] MESS! HIM! UUUUP! |
| `g_whisper` | [whispering, tearful, overwhelmed by beauty] He messed him up. |
| `g_yeah` | [one long ecstatic scream] YEEEEAAAAAAAAAAAAHHHH! |
| `g_one` | [hoarse, ecstatic, coughing smoke, shouting] ONE PUNCH! He did it in ONE PUNCH! |

## Credits

On the end card:

- Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.
- People: MakeHuman (CC0). Music in hit five: Chopin, Nocturne op. 9 no. 2, played in code.

Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

31 shots.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | The dispute | 3.8 | Two gentlemen on the pavement, fists up. A wallet lies between them on a clean handkerchief. "Give me back my wallet." |
| S02 | With our fists | 4.5 | The frog boss is as polite as ever. "Certainly. We fight for it. With our fists." |
| S03 | Uh... fine | 3.3 | Spaghetti Hands raises his fists. They are spaghetti. They fall straight back down. "Uh... fine." |
| S04 | A passer-by | 4.0 | A man from the gym walks past behind them with his shake. He stops dead. "Wait. Wait, is that a fight?" |
| S05 | Oh yeah | 2.9 | Best day of his life. The shake falls. "Oh YEAH! FIGHT!" |
| S06 | Hit one | 3.0 | A perfect professional wind-up. The noodles go "flap" on his lapel. The frog does not move. One spot of sauce. |
| S07 | He felt that | 2.9 | "OHHH! He FELT that!" |
| S08 | Dry clean only | 3.5 | The frog looks down at the spot. Behind him: DRY CLEANING. "This is dry clean only." |
| S09 | Hit two | 4.6 | Over the top. The noodles land on his head like a wig, and slide off. "Mess him UP, man! YEAH! Mess him UP!" |
| S10 | Underneath | 2.5 | He tears off his tracksuit top. Under it is the same tracksuit top. |
| S11 | Hit three | 3.0 | One noodle finger touches the end of his nose. He blinks one eye. Then the other. |
| S12 | Who taught him that | 2.5 | He has a lamp post by the neck and shakes it. "WHO TAUGHT HIM THAT?!" |
| S13 | I play the piano | 2.8 | "Nobody. I play the piano." |
| S14 | Hit four | 2.9 | An uppercut. The noodles go up under his chin, and come down on Spaghetti Hands. |
| S15 | Where you want him | 3.0 | Steam comes out of his ears. "YOU GOT HIM RIGHT WHERE YOU WANT HIM!" |
| S16 | Take your time | 2.1 | The frog waits. "Take your time." |
| S17 | Hit five | 4.7 | A flurry. He is playing the frog's belly like a piano. "Is this... Chopin?" "Yes." |
| S18 | Show him the pain | 4.1 | He is the colour of a tomato and starts to glow. The sky goes dark. "SHOW PAIN! YEAH! SHOW HIM THE PAIN!" |
| S19 | Mess him up | 4.4 | His feet leave the ground. The pavement cracks. Lightning. "MESS! HIM! UUUUP!" |
| S20 | Do you know him | 4.0 | Everything that is not nailed down hangs in the air. The two gentlemen look at him. "Do you know him?" "No." The snail has reached the wallet. |
| S21 | Hit six | 3.1 | No sound at all. One single noodle, very slowly, touches his lapel. Pip. |
| S22 | He messed him up | 3.4 | Silence. A tear runs down. He whispers: "He messed him up." |
| S23 | Lift-off | 2.4 | He crouches in the air, and leaves. |
| S24 | Through the clouds | 1.7 | He goes through the clouds. |
| S25 | Orbit | 3.6 | Space. Dead silence. He goes past, still cheering, and away around the world. |
| S26 | Shall we | 4.4 | The sun is back. The two gentlemen look up, then at each other. "Shall we continue?" "Please." In front of them the snail leaves with the wallet. |
| S27 | Hit seven | 3.5 | Another limp swing. At the very moment the noodles touch him, the Gym Guy comes back round the world. Two shoes are left. |
| S28 | Dry cleaning | 2.1 | They go through the front of the dry cleaner's. |
| S29 | One punch | 5.3 | He stands in the rubble, black and smoking. The hole in the wall next to him has the shape of a frog. "He did it in ONE PUNCH!" |
| S30 | Seven | 4.6 | The frog hangs outside the dry cleaner's on a hanger, in a plastic bag. The suit is spotless. "It was seven." The snail goes by with the wallet. |
| S31 | End card | 3.8 | MESS HIM UP, in spaghetti. |
