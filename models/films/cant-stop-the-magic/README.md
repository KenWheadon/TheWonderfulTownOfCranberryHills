# Can't Stop the Magic

Taco Shoes Guy does skateboard tricks at the Cranberry Hills skate park. He has no skateboard, he has two loaded tacos. Three people in helmets tell him, one after the other, that you can't use a skate park like that, that he is getting food everywhere, and that it's gonna attract the rats. He is very busy making up names for tricks. Then it attracts the rats.

Not on the playlist yet. Watch it here: [cant-stop-the-magic.mp4](cant-stop-the-magic.mp4), 1:03, 1280x720.

## Set it up

```
python models/tools/setup_film.py cant-stop-the-magic
cd workspace/cant-stop-the-magic/film
python film.py board --shot S01
```

- Code: [`film/`](film/). The shot list is [`shots.py`](film/shots.py), the skate park and the three skaters [`place.py`](film/place.py), what he does in the half-pipe and what falls out of his shoes [`skate.py`](film/skate.py), the small rats [`rats.py`](film/rats.py), things that happen once, like a wave of rats or a cloud of dust [`props_.py`](film/props_.py), Fat Rat [`rat.py`](film/rat.py)
- Script: [SCRIPT.md](SCRIPT.md)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line, cut and made by [`voices.py`](film/voices.py). [`hearlines.py`](film/hearlines.py) has two speech recognisers listen to them, alone or in the finished sound
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clip (CMU): 77_02
- No Poly Haven assets and no recorded sound effects: the set is made in code, and [`mix.py`](film/mix.py) makes every sound and all the music

## Voices

| Character | Lines | Voice |
|---|---|---|
| Taco Shoes Guy | `t_*` | ElevenLabs `rHWSYoq8UlV0YIBKMryp`, the voice he had in Shell Company, `eleven_v4`, one recording cut into ten lines. "SOW!" is his own "cow" with an S made of noise in front of it, because he said "so" |
| Man, who reads every sign | `m_*` | Kokoro, half `am_michael`, half `am_echo`, a semitone and a half down |
| Bro | `b_*` | Kokoro, `af_nova` .7 and `af_nicole` .3, a little lower |
| Dude | `d_*` | Kokoro, `am_onyx` .6 and `am_puck` .4, a little lower |
| Fat Rat | `f_*` | Kokoro `bm_fable`, a semitone and a half up, as in Mood Lighting, and a little slower |

## Credits

On the last card:

- Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.
- People: MakeHuman (CC0).

Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

24 shots.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | Rule three | 2.6 | The rules of the skate park: wear a helmet, take turns, no food. Two loaded tacos slide along the top of the sign, with a man in them. CRUNCH. |
| S02 | Drop in | 3.0 | He lands in the half-pipe and takes off across it. Three skaters in helmets wait for their turn. On the bench, Fat Rat reads a lovely book. |
| S03 | Whoa, man | 3.5 | Their heads follow him, left and then right. Man: "Whoa, man. You can't use a skate park like that." |
| S04 | These jumps are sick | 3.5 | Over the edge, and way over it. "Yeah! Whoa! These jumps are SICK! Woo!" |
| S05 | The cheese grater | 1.8 | Both tacos grind along the steel edge of the ramp. It grates the cheese. |
| S06 | Everywhere | 3.1 | It snows cheese on all three of them. Nobody moves. Bro: "Bro. You're getting food everywhere." |
| S07 | Triple half pipe flip | 3.2 | "Woohoo! TRIPLE HALF PIPE FLIP!" Three flips, and a spiral of salsa behind him. |
| S08 | Cow | 1.1 | He makes up the next one as he goes. In the air, on all fours: "COW!" |
| S09 | Sow | 1.1 | Still in the air, lying on his side with his head on his hand: "SOW!" |
| S10 | Simple do | 2.4 | "Simple do." He slides along the bottom of the ramp, standing perfectly still. |
| S11 | Just standing | 2.2 | Three helmets watch him go by. Man: "That one's just standing." |
| S12 | The rats | 3.5 | Dude follows the trail of food with his eyes, all the way to the drain. "Dude, you can't do that. It's gonna attract the rats." |
| S13 | Already here | 3.0 | Fat Rat lowers his book. There is lettuce on his head. "I was already here." |
| S14 | The magic | 2.8 | He has not heard any of this. "Yeah! CAN'T STOP THE MAGIC!" |
| S15 | They were not | 2.4 | The storm drain behind the bench. First two eyes. Then all of them. |
| S16 | The wave | 3.2 | He goes up one side, and they go up after him. He comes down, they come down. He has not noticed. |
| S17 | Reverse Tuesday | 2.6 | "REVERSE TUESDAY!" He takes off, and so do they. Against the sky, it is beautiful. |
| S18 | Crunch | 2.2 | They catch up with the tacos. Crunch, crunch, crunch, and there is a bare foot. |
| S19 | ...The magic | 2.2 | He looks down. The music stops. Very quietly: "...The magic." |
| S20 | Lovely | 2.0 | Straight below him: Fat Rat, with a napkin and a plate, who has been waiting for his. "How lovely." |
| S21 | Thud | 1.8 | A cloud of lettuce. Silence. The three helmets look at it. |
| S22 | Can't stop it | 2.8 | Out of the cloud, on Fat Rat: "CAN'T! STOP! THE MAGIC!" The rats on the edge are still chewing. |
| S23 | Like that | 4.4 | Under the feet, Fat Rat is perfectly calm. "Excuse me. You cannot use a rat like that." |
| S24 | The title | 3.0 | Off they go, up the other side. The title: CAN'T STOP THE MAGIC. |
