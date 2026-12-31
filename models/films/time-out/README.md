# Time Out

There is one slice of pie left at Doreen's Diner, and a line for it. Vice Principal Void, a hole full of stars in half-moon glasses, tells everybody in front of it what they are doing wrong, and sends them to the shadow dimension for three seconds. From the inside, three seconds are centuries. Mr. Noon comes back with no time left for pie, the woman with chips comes back with soggy ones, and the blind Cyclops coughs up moldy pastrami. Then nobody is left between Vice Principal Void and the pie. Except a goat.

Not on the playlist yet. This is the second cut. Watch it here: [time-out.mp4](time-out.mp4), 1:34, 960x540.

## Set it up

```
python models/tools/setup_film.py time-out
cd workspace/time-out/film
python film.py board --shot S01
```

- Code: [`film/`](film/). The shot list is [`shots.py`](film/shots.py), the diner, the shadow dimension and who is in them [`place.py`](film/place.py), Vice Principal Void, the hole in the floor and what it does to people [`void.py`](film/void.py), small things that happen once, like a soggy chip or a napkin [`extras.py`](film/extras.py)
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
| Blind Cyclops | none | His words come out as pastrami. The subtitles say what he meant |
| The goat, the woman with chips | none | They say nothing here |

## Credits

On the last card:

- Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.
- People: MakeHuman (CC0). Animals: maxliebscher, animaJS (MIT).

Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

39 shots.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | Last slice | 1.9 | Doreen's Diner. There is one slice of pie. The card says so, and so does Doreen. "Last slice." |
| S02 | Please wait your turn | 2.4 | Everybody would like it, so there is a line. Mr. Noon, a woman who eats chips very loudly, the blind Cyclops, and a goat in a tie. PLEASE WAIT YOUR TURN. |
| S03 | I'd like that one | 2.5 | Mr. Noon is first. "Ma'am. I'd like that one." There is only one, but he points at it, to be sure. |
| S04 | Somebody minds | 2.1 | Behind him, a shadow that belongs to nobody gets up off the floor. |
| S05 | We do not point | 2.3 | VICE PRINCIPAL VOID. It is taller than the room would like, it has half-moon glasses, and it has the longest finger in town. It points it at him. "We do not point." |
| S06 | Three seconds | 1.6 | It does not get angry. It gets precise. "Three seconds." |
| S07 | Down | 1.8 | The floor opens. Mr. Noon goes to the shadow dimension. His hat needs a moment longer. |
| S08 | One | 0.8 | The clock on the wall. One second. |
| S09 | The shadow dimension | 2.4 | The shadow dimension. It goes on for ever in every direction, and it has one corner. He has been told to face it. |
| S10 | 200 years later | 2.2 | He counts. 200 YEARS LATER, he is still counting. The clock is not. |
| S11 | Still the first second | 2.8 | STILL THE FIRST SECOND. He has run out of wall. He has a beard to the floor, and he has made friends with the chair. |
| S12 | Two, three | 1.3 | Two. Three. Ding. |
| S13 | Welcome back | 2.5 | He comes up like a lift. It is him, but somebody has turned him off. "Welcome back." |
| S14 | Any pie? | 1.8 | Doreen saw nothing unusual. "You want any pie, hon?" |
| S15 | No time left | 4.0 | He is a clock. He has just seen all of it go by. "No. There's no time left for pie." |
| S16 | One less | 2.8 | And he just leaves. Vice Principal Void looks at the pie. Then it was not looking at the pie. |
| S17 | Next | 1.7 | The next one steps up. CRUNCH. It is the loudest chip in town. |
| S18 | We do not crunch | 2.1 | "We do not crunch." It says so to her. It stands closer to the pie than it did. |
| S19 | Alone with it | 3.9 | Down she goes. Three seconds is not long. It is long enough to smell a pie. Sniiiiff. Ding. It was standing up straight the whole time. |
| S20 | Soggy | 2.6 | She comes back grey. She has one more chip. It hangs there. It drips. |
| S21 | No crunch | 2.1 | She eats it anyway. It goes in like a wet sock. There is no crunch. |
| S22 | Two less | 2.1 | She takes her bag home. Vice Principal Void has moved again. |
| S23 | We do not stare | 2.9 | The blind Cyclops. "We do not stare." He would like to explain, politely, and gets as far as one slice of pastrami. |
| S24 | Nobody is looking | 3.4 | One. The longest finger in town hooks itself round the pie stand. Two. The pie comes a little closer. Three. Ding. The pie is back where it was. |
| S25 | I will be leaving now | 3.0 | He comes back, very grey, and coughs. He says he will be leaving now. It has been centuries. The pastrami has gone moldy, and the nutmeg comes out in lumps. |
| S26 | Not on the pie | 2.2 | Splat. It lands on the counter, with fur on it. One lump of nutmeg rolls towards the pie. A dark hand is there first. |
| S27 | And then there is nobody | 2.8 | The Cyclops ducks out. Everybody else is gone. Vice Principal Void steps up to the counter. PLEASE WAIT YOUR TURN. |
| S28 | One pie, please | 2.3 | It has a napkin. It has its own fork. It has had them the whole time. "One pie, please." |
| S29 | There's a line, hon | 2.0 | Doreen looks past it. Then she looks lower. "There's a line, hon." |
| S30 | Behind it | 2.6 | It looks behind it. There is nobody there. It looks lower. |
| S31 | A goat | 1.8 | He is wearing a tie. He has been waiting very nicely. |
| S32 | I cut in front of a goat | 3.0 | Its eyes go very wide, and very small in the middle. "I cut in front of a goat." |
| S33 | The rules are the rules | 4.1 | The rules are the rules. The finger comes up. It takes a while to turn it round. "That is wrong." "Three seconds." |
| S34 | Down it goes | 1.4 | Down it goes. The glasses follow. The goat watches. |
| S35 | Three seconds, for the goat | 2.5 | One. The goat was next. Two. The goat eats everything. Three. |
| S36 | It waits its turn | 2.4 | Ding. It comes up where it should have been: at the back of the line. It has been away. For it, that was home. |
| S37 | How was it? | 1.4 | "How was it?" Beside her there is an empty plate, and a goat with nothing to say. |
| S38 | Not long enough | 3.5 | It thinks about that, for as long as the drink lasts. "Not long enough." |
| S39 | Time Out | 3.0 | The title, in the only corner there is. Somebody has left a hat on the chair. |
