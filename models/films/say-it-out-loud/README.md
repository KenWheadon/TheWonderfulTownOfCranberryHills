# Say It Out Loud

Karaoke day at Doreen's Diner: one song, one soup. The mime and the blind Cyclops would like some soup, so they sing a duet. The mime makes no sound and the Cyclops's words come out as pastrami. Then a slice lands on the salad of the goat in the tie, who eats everything, the words included, and has a very good voice.

Not on the playlist yet. This is the first finished cut. Watch it here: [say-it-out-loud.mp4](say-it-out-loud.mp4), 1:50, 960x540.

## Set it up

```
python models/tools/setup_film.py say-it-out-loud
cd workspace/say-it-out-loud/film
python film.py board --shot S01
```

- Code: [`film/`](film/). The shot list is [`shots.py`](film/shots.py), the place and who lives in it [`place.py`](film/place.py), hands, seats, things in the air [`acting.py`](film/acting.py)
- Script and the words of the song: [SCRIPT.md](SCRIPT.md)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line, and one per singer
- The clock that everything keeps time to: [`beats.py`](film/beats.py). 14 pictures a beat, about 103 beats a minute
- The song: [`song.py`](film/song.py), sung with [`singer.py`](film/singer.py). [`songcheck.py`](film/songcheck.py) has two speech recognisers listen to it, [`hearmix.py`](film/hearmix.py) to the finished sound
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clip (CMU): 77_02
- No Poly Haven assets and no recorded sound effects: the set is made in code, and [`mix.py`](film/mix.py) makes every sound and all the music

## Voices

| Character | Lines | Voice |
|---|---|---|
| The goat in the tie | `g_song`, `g_soup` | Kokoro `bm_george`, sung |
| Doreen | `d_*` | Kokoro, half `af_sarah`, half `af_kore`, a little lower |
| Mr. Noon | `n_beau`, `n_song` | Kokoro, half `am_fenrir`, half `am_onyx`, a little lower |
| Cheeto Clown, singing | `c_song` | Kokoro, half `am_adam`, half `am_puck` |
| Pig Man, singing | `p_song` | Kokoro, half `am_eric`, half `am_liam` |
| The mime | `q_song` | None. The recording only moves his lips and is never heard. The same goes for `g_quiet`, the goat's silent verse |
| Blind Cyclops | `y_song` | None. The recording only moves his lips. It comes out as pastrami |

## Credits

On the last card:

- Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.
- People: MakeHuman (CC0). Animals: maxliebscher, animaJS (MIT).

Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

37 shots. From S05 to S32 every shot is a whole number of beats long.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | One song, one soup | 3.0 | Doreen's Diner. The soup smells wonderful. The card says KARAOKE. ONE SONG = ONE SOUP. "One song. One soup." |
| S02 | A duet | 3.6 | The mime and the blind Cyclops would like some soup. "What are you boys singing?" The mime tells her. It takes a while. Nothing comes out. |
| S03 | He tells her too | 2.6 | The Cyclops tells her too. He is very polite. It comes out as pastrami. |
| S04 | She has a taste | 3.4 | There is a slice on her order pad. She tastes it. Now she knows what he said. "A duet." |
| S05 | Say It Out Loud | 2.3 | The song starts. SAY IT OUT LOUD. A duet. On the stools: Mr. Noon, Cheeto Clown and Pig Man. At the little table, the goat who drove here has a salad. |
| S06 | The mime sings | 4.7 | The mime takes the first verse. I HAVE SO MUCH TO SAY. He gives it everything he has. There is no sound at all. |
| S07 | Tough crowd | 2.3 | The audience. The goat chews. Somebody blinks. |
| S08 | Sing louder | 2.3 | The karaoke machine has a suggestion. SING LOUDER. |
| S09 | Louder | 2.3 | He sings louder. The veins are out, the whole town can see how loud it is. SO MUCH TO SAY! Nothing. |
| S10 | Here comes the good part | 4.7 | The Cyclops has the second verse. He has a lovely feeling for it. HERE COMES THE GOOD PART. Then it comes. |
| S11 | In the front row | 2.3 | SPLAT, on the beat. Mr. Noon gets it in the face. It is a quarter to pastrami. |
| S12 | That is meat | 2.3 | The machine has another suggestion. THAT IS MEAT. |
| S13 | No song, no soup | 2.3 | Doreen has rules, and one of them is walking away. "No song. No soup." The soup slides back along the counter. |
| S14 | Both of them, louder | 2.3 | Here is the chorus. SAY IT! SAY IT! They both do. Nothing on the right. Pastrami on the left. |
| S15 | One slice | 2.3 | One slice goes further than the others. It crosses the whole diner, turning, and lands on a salad. |
| S16 | He tries it | 2.3 | The goat looks at it. The goat eats everything. He eats that. |
| S17 | SAY IT! | 2.3 | His eyes go wide. He opens his mouth, and out comes everything the Cyclops ever wanted to say, in a voice you could rent out. "SAY IT! SAY IT!" |
| S18 | Out loud | 2.3 | "SAY IT OUT LOUD!" Every head in the diner turns. |
| S19 | He knows the words | 2.3 | The Cyclops knows those words. They are his. He says some more of them, and the goat goes and gets them. |
| S20 | A trio | 2.3 | "SAY IT OUT LOUD!" Now there are three of them, and one of them can sing. |
| S21 | One for everybody | 2.3 | The words are in the pastrami, and there is plenty. One for Mr. Noon, one for Cheeto Clown, one for Pig Man. On the beat. |
| S22 | They all know it | 2.3 | They swallow. "SAY IT OUT LOUD!" None of them had ever heard this song before. |
| S23 | The whole diner | 4.7 | Second time round, on their feet. The goat has the tune, everybody else has a mouthful. |
| S24 | His turn | 2.3 | The second verse belongs to the mime. Everybody looks at him. Hm. |
| S25 | Invisible sandwich | 4.7 | He knows how this works now. He takes some bread that is not there, some pastrami that is not there, and cuts the crusts off. The goat eats everything. |
| S26 | So much to say | 2.9 | The goat opens his mouth and sings the mime's verse. I HAVE SO MUCH TO SAY. There is not one sound. |
| S27 | Beautiful | 1.8 | Mr. Noon, a hard man, with pastrami on his face. "Beautiful." |
| S28 | A deep breath | 2.3 | The Cyclops takes the deepest breath of his life. |
| S29 | All of it | 2.3 | Everything he has, all at once. The goat eats all of it. "SAY IT! SAY IT!" |
| S30 | Everybody | 2.3 | "SAY IT OUT LOUD!" From the counter to the stage. |
| S31 | Say it out loud | 3.5 | One last time, a little higher. "SAY IT! SAY IT! SAY IT OUT..." |
| S32 | LOUD | 4.1 | "...LOOOUD!" He holds it. It starts to sound like a goat. Behind him, a mime is crying with joy. |
| S33 | A hundred | 2.7 | Silence. A nutmeg rolls off the stage. The machine adds it all up. 100. ENJOY YOUR SOUP. |
| S34 | One soup | 3.8 | "One song. One soup." Doreen puts it down in front of the one who sang. She is very fair. |
| S35 | A small point | 3.6 | They look at the soup. They look at each other. The mime says plenty. The Cyclops raises it, politely. |
| S36 | That is our soup | 7.0 | The goat eats that too. "THAT... IS... OUR... SOUUUUP!" "It sure is, hon." |
| S37 | Say It Out Loud | 3.2 | The title, on the machine. |
