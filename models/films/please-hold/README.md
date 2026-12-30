# Please Hold

Madame Hem calls the police: there is a snail in her shop, and he is not buying anything. They put her on hold. The hold music is the police, all of them, live, and it is so good that nobody notices the Snail, the shop, or the open cell.

Not on the playlist yet. This is the first finished cut. Watch it here: [please-hold.mp4](please-hold.mp4), 1:07, 960x540.

## Set it up

```
python models/tools/setup_film.py please-hold
cd workspace/please-hold/film
python film.py board --shot S01
```

- Code: [`film/`](film/). The shot list is [`shots.py`](film/shots.py), the place and who lives in it [`place.py`](film/place.py), hands, seats, things in the air [`acting.py`](film/acting.py)
- Script and the words of the song: [SCRIPT.md](SCRIPT.md)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line, and one per singer
- The clock that everything keeps time to: [`beats.py`](film/beats.py). 12 pictures a beat, 120 beats a minute, with a shuffle
- The song: [`song.py`](film/song.py), sung with [`singer.py`](film/singer.py). [`songcheck.py`](film/songcheck.py) has two speech recognisers listen to it, [`hearmix.py`](film/hearmix.py) to the finished sound
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clip (CMU): 77_02
- No Poly Haven assets and no recorded sound effects: the set is made in code, and [`mix.py`](film/mix.py) makes every sound and all the music

## Voices

| Character | Lines | Voice |
|---|---|---|
| Madame Hem | `h_*` | Kokoro, the voice she has in How Do I Look? |
| The first officer, the lead | `o_*` | Kokoro `am_eric` |
| The second officer, high | `s_song` | Kokoro, half `af_sky`, half `bf_lily` |
| The third officer, middle | `t_song` | Kokoro, half `am_liam`, half `am_michael` |
| The big one, bass | `b_call`, `b_song` | Kokoro, half `am_onyx`, half `bm_lewis` |
| The burglar, one note | `r_song` | Kokoro `am_puck` |
| The Snail | | None. He never says a word |

## Credits

On the last card:

- Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.
- People: MakeHuman (CC0). Animals: maxliebscher, animaJS (MIT).

Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

25 shots. From S06 to S22 every shot is a whole number of beats long.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | A snail in my shop | 4.0 | Madame Hem's clothes shop. She is on the telephone. "Police? There is a snail in my shop." Behind her back, or as near as makes no difference, a snail in a mask looks at a till. |
| S02 | Is he buying anything? | 1.9 | The police station. The first officer is a careful man. "Is he buying anything?" |
| S03 | No. He is not. | 2.6 | The Snail looks at her. She looks at the Snail. The till is no longer on the counter. "No. He is not." |
| S04 | Please hold | 2.6 | "Please hold." He takes the telephone from his ear, and from his pocket, a pitch pipe. Toot. |
| S05 | Every telephone in the building | 2.6 | They get up from their desks. They know what this is. All the other telephones are ringing. In the cell, a burglar gives up on his nap. |
| S06 | All of our officers | 4.0 | "All of our officers are busy right now." This is true. It is all of them. |
| S07 | Please stay on the line | 2.0 | Madame Hem has a face for this. "Please stay on the line." |
| S08 | Somehow | 2.0 | "We'll get to you somehow." The Snail goes by with a rail of coats. He keeps very good time. |
| S09 | Please hold! | 2.0 | "Please hold!" "Please hold!" They have rehearsed the hands. The poster behind them has a snail on it. |
| S10 | A finger | 2.0 | One of her fingers has started without her. Three hat boxes leave the counter behind her back, one at a time. On the beat. |
| S11 | A shoulder | 2.0 | Then a shoulder. She is still furious from the neck up. "Somebody's coming..." Nobody is coming. |
| S12 | So please, please hold | 2.0 | "...so please, please hold!" All four mean it, right into the telephone. |
| S13 | Your call | 4.0 | The big one steps forward and takes the telephone. This is the part where he talks. "Your call... is very important..." |
| S14 | To us | 2.0 | "...to us." Nobody has ever said that to Madame Hem before. |
| S15 | Meanwhile | 2.0 | In the cell, the burglar has noticed that nobody is looking. Click. Click. Click. On the beat, because he is only human. |
| S16 | Try it on | 2.0 | "Please hold! Please hold!" Madame Hem has taken the telephone for a walk. It is a long cord and a good runway. |
| S17 | Five, six | 2.0 | "Please hold! Please hold!" The dancing is very good. The burglar tiptoes out behind it. The sack says NOT MINE. |
| S18 | Everything | 2.0 | "Somebody's coming, so please, please..." The Snail has everything now, and the cord is in his way. She lifts it for him. It would be rude not to. |
| S19 | Please, please, please | 2.0 | "Please, please, pleeease..." Here comes the big finish. There is a high note in it. They look at each other. Nobody has it. |
| S20 | He has it | 2.0 | Silence. The burglar is one step from the street door. He has the note. He has always had the note. He should go. He puts down the sack. |
| S21 | Hold | 4.0 | "HOOOOLD!" There it is, right on top. All five of them, with one leg out. The cell door swings shut behind him. Clang. |
| S22 | And hold | 2.0 | Madame Hem holds. She holds it beautifully. |
| S23 | How can we help? | 5.4 | "Police. How can we help?" She opens her eyes. There is no shop left in the shop. She looks left. She looks right. |
| S24 | Put me back | 4.2 | She thinks about it. Through the window, a very tall pile of clothes leaves, in no hurry. "Could you put me back on hold?" |
| S25 | Please Hold | 3.4 | The title, on the wall of the station, over the row of telephones. One of them is ringing. |
