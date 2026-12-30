# Time Out

There is one slice of pie left at Doreen's Diner, and a line for it. Mr. Noon points at the pie. We do not point, says Vice Principal Void, a hole full of stars in half-moon glasses, and sends him to the shadow dimension for three seconds. From the inside, three seconds are centuries. Everybody comes back grey and hollow for a few minutes, except Doreen, who works doubles. Then Vice Principal Void finds out that it cut in line.

Not on the playlist yet. This is the first finished cut. Watch it here: [time-out.mp4](time-out.mp4), 1:36, 960x540.

## Set it up

```
python models/tools/setup_film.py time-out
cd workspace/time-out/film
python film.py board --shot S01
```

- Code: [`film/`](film/). The shot list is [`shots.py`](film/shots.py), the diner, the shadow dimension and who is in them [`place.py`](film/place.py), Vice Principal Void, the hole in the floor and what it does to people [`void.py`](film/void.py), small things that happen once [`extras.py`](film/extras.py)
- Script: [SCRIPT.md](SCRIPT.md)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line, made by [`voices.py`](film/voices.py). [`hearlines.py`](film/hearlines.py) has two speech recognisers listen to them, alone or in the finished sound
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clip (CMU): 77_02
- No Poly Haven assets and no recorded sound effects: the set is made in code, and [`mix.py`](film/mix.py) makes every sound and all the music

## Voices

| Character | Lines | Voice |
|---|---|---|
| Vice Principal Void | `v_*` | Kokoro, half `bf_emma`, half `bm_lewis`, speed .86, two semitones down, with the same voice an octave lower just under it (`voices.under`) |
| Doreen | `d_*` | Kokoro, half `af_sarah`, half `af_kore`, a little lower |
| Mr. Noon | `n_*` | Kokoro, half `am_fenrir`, half `am_onyx`, a little lower. Hollow, he is slower and lower still |
| The mime | none | He never speaks (Creator) |
| Blind Cyclops, the goat, the woman with chips, the man in the loud shirt | none | They say nothing here. The Cyclops gets as far as one slice of pastrami |

## Credits

On the last card:

- Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.
- People: MakeHuman (CC0). Animals: maxliebscher, animaJS (MIT).

Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

40 shots.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | Last slice | 1.9 | Doreen's Diner. There is one slice of pie. The card says so, and so does Doreen. "Last slice." At the far end of the counter stands a goat in a tie. |
| S02 | Please wait your turn | 2.0 | Everybody would like it, so there is a line. Mr. Noon, the mime, a woman with chips, a man in a shirt, and the blind Cyclops. PLEASE WAIT YOUR TURN. |
| S03 | I'd like that one | 2.5 | Mr. Noon is first. "Ma'am. I'd like that one." There is only one, but he points at it, to be sure. |
| S04 | Somebody minds | 2.1 | Behind him, a shadow that belongs to nobody gets up off the floor. |
| S05 | We do not point | 2.3 | VICE PRINCIPAL VOID. It is taller than the room would like, it has half-moon glasses, and it has the longest finger in town. It points it at him. "We do not point." |
| S06 | Three seconds | 1.6 | It does not get angry. It gets precise. "Three seconds." |
| S07 | Down | 1.8 | The floor opens. Mr. Noon goes to the shadow dimension. His hat needs a moment longer. |
| S08 | One | 0.8 | The clock on the wall. One second. |
| S09 | The shadow dimension | 2.4 | The shadow dimension. It goes on for ever in every direction, and it has one corner. He has been told to face it. |
| S10 | 200 years later | 2.2 | He counts. 200 YEARS LATER, he is still counting. The clock is not. |
| S11 | Still the first second | 2.8 | STILL THE FIRST SECOND. He has run out of wall. He has a beard to the floor, and he has met somebody. |
| S12 | Two, three | 1.3 | Two. Three. Ding. |
| S13 | Welcome back | 2.6 | He comes up like a lift. It is him, but somebody has turned him off. "Welcome back." |
| S14 | I named the chair | 2.2 | He looks at something a long way behind the kitchen. "I named the chair." |
| S15 | What'd you name it? | 1.5 | Doreen has time. "What'd you name it, hon?" |
| S16 | Chair | 2.3 | He thinks back over all of it. "...Chair." |
| S17 | He'll be fine | 2.0 | "He'll be fine in a few minutes." The mime is next. He leans on a wall that is not there and tries to look like nobody. |
| S18 | We do not lean | 1.9 | "We do not lean." On what, nobody asks. |
| S19 | Everybody waits | 4.7 | Down he goes, still leaning. Three seconds is not long, if you are somebody else. She has three chips. Ding. |
| S20 | He goes on leaning | 3.2 | He comes back grey and leans on his wall. It is not there any more. He falls over in total silence. Then he goes on leaning, on the floor. |
| S21 | No crumbs | 2.0 | It is quicker now. Crunch. "No crumbs." |
| S22 | Too loud | 1.7 | He has not said anything. It means the shirt. "Too loud." |
| S23 | No staring | 2.2 | The blind Cyclops. "No staring." He would like to explain, and gets as far as one slice of pastrami. |
| S24 | Ding, ding, ding | 2.5 | Three seconds later, on the dot. Ding. Ding. Ding. |
| S25 | Nothing | 2.2 | She eats another chip. It does not make a sound. Behind her, the Cyclops says one last thing. |
| S26 | Single file | 2.5 | A quiet line, at last. Vice Principal Void goes past them, to the counter. The goat is a little closer than he was. |
| S27 | No elbows | 1.8 | Doreen has both elbows on the counter, more or less, and a coffee to pour. "No elbows." |
| S28 | The coffee stays | 4.6 | Down she goes. The coffee pot stays where it is, and pours. One. Two. Three. Ding. She takes it back. The cup is exactly full. |
| S29 | Did it work? | 2.0 | It looks at her over its glasses. Then through them. "Did it work?" |
| S30 | I work doubles | 1.8 | She has been to worse. "I work doubles, hon." |
| S31 | One pie, please | 1.9 | It moves on. It folds its hands, and it says please. "One pie, please." |
| S32 | It wears off | 3.7 | Behind it, a few minutes are over. Pop. "Excuse me. I was next." |
| S33 | Who was next | 2.0 | Slowly, it turns round. There is a line. It is not in it. |
| S34 | I cut in line | 2.6 | Its eyes go very wide, and very small in the middle. "I cut in line." |
| S35 | The rules are the rules | 4.1 | The finger comes up. It takes a while to turn it round. "That is wrong." "Three seconds." |
| S36 | Three seconds, for the goat | 4.0 | Down it goes. The glasses follow. One. Two. The goat eats everything. Three. |
| S37 | The back of the line | 2.4 | Ding. It comes up at the end of the line, where it should have been. It has been away. For it, that was home. |
| S38 | How was it? | 1.4 | "How was it?" Beside her there is an empty plate, and a goat with nothing to say. |
| S39 | Too short | 3.4 | It thinks about that, for as long as the drink lasts. "Too short." |
| S40 | Time Out | 3.0 | The title, in the only corner there is. Somebody has left a hat on the chair. |
