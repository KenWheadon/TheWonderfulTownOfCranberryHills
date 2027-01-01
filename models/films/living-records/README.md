# Living Records

A music video for the record shop where you hear a song for the last time. The records are alive, and sing themselves. Vice Principal Void runs the place. Once you have heard a song there you can never hear it again: it is taken out of your head, and goes on the shelf in a jar. The songs are classics, or so they say. Nobody can recall one. Please don't come on down.

The shop, the rule, "Please don't come on down" and who runs it are the creator's. The words of the song, the signs, the shots and the goat are drafts by Claude, for the creator to change.

Not on the playlist yet. Watch it here: [living-records.mp4](living-records.mp4), 2:27, 960x540. The song alone, without the sounds of the film: [`models/music/living-records`](../../music/living-records/).

## Set it up

```
python models/tools/setup_film.py living-records
cd workspace/living-records/film
python film.py board --shot S01
```

- Code: [`film/`](film/). The shot list is [`shots.py`](film/shots.py), in beats of the song; the shop, the street and the back room [`place.py`](film/place.py); the living records, notes, jars and the gramophone [`records.py`](film/records.py)
- Script: [SCRIPT.md](SCRIPT.md)
- Storyboard: [storyboard.jpg](storyboard.jpg), made by [`storyboard.py`](film/storyboard.py)
- Voice recordings: [`vo/`](vo/). All but the goat's are made by the song's own `sing.py`; the goat's by [`goatsong.py`](film/goatsong.py)
- Sound: the song's `mix.py` with `FILM=` this film's `film` folder. It then starts where the film starts, ends where it ends, and calls [`effects.py`](film/effects.py) for what is seen: the lid, the stamp, the crunch, the goat
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clip (CMU): 77_02. No Poly Haven assets and no recorded sound effects

## Voices

| Character | Files | Voice |
|---|---|---|
| Vice Principal Void | `v_*` | Kokoro, half `bf_emma`, half `bm_lewis`, as in Time Out |
| The Living Records | `s_song`, `a_song`, `t_song`, `b_song` | Kokoro, see [the song](../../music/living-records/) |
| The goat in the tie | `g_song` | Kokoro `bm_george`, as in Say It Out Loud |
| Mr. Noon, the woman with chips, the blind Cyclops | none | They only listen. Once |

Two speech recognisers wrote down nearly every line of the finished sound correctly. "Hear it once" is the weakest. Nobody has listened to the mix.

## Credits

On the last shot:

- Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.
- People: MakeHuman (CC0). Animals: maxliebscher, animaJS (MIT).

Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

45 shots.

| Shot | Name | Seconds | What happens | Heard |
|---|---|---|---|---|
| S01 | The needle | 3.2 | A record lies on the turntable. It has a face, and it can see the needle coming. The needle is brought down by the longest finger in town. | (crackle) |
| S02 | Please do not come on down | 2.2 | The best record shop in Cranberry Hills. The sign in the window says PLEASE DON'T COME ON DOWN. |  |
| S03 | Welcome | 3.2 | VICE PRINCIPAL VOID runs it. "Welcome to Living Records." The records stand up straight. | Void: "Welcome to Living Records." |
| S04 | Once | 3.2 | There is one rule. The finger comes up. "You may listen... once." | Void: "You may listen... once." |
| S05 | Off the shelf | 4.3 | MR. NOON would like a record. The records on the shelf would like him to pick somebody else. | Pick a record off the shelf. |
| S06 | It sings | 4.3 | It clears its throat, and sings. You can see that it is good: there are notes. | It will sing to you itself. |
| S07 | Hold it close | 4.3 | He holds it close. It spins. He has never heard anything like it, and he never will. | Hold it close, and hear it spin. |
| S08 | The last time | 2.4 | Then it is over, and the longest finger in town takes the song out of his head. | That's the last time. |
| S09 | Breathe it in | 1.9 | It goes in a jar. First, Vice Principal Void has a smell of it. | Breathe it in. |
| S10 | The records | 2.2 | THE LIVING RECORDS. Four of them, in harmony, looking as if they had been told to. | LIVING RECORDS! |
| S11 | And the management | 2.2 | The management joins in. | LIVING RECORDS! |
| S12 | A last goodbye | 4.3 | The one that sang waves goodbye. The colour goes out of it, and it falls over. | Every song's a last goodbye. |
| S13 | Again | 2.2 | The others carry on. They are professionals. | LIVING RECORDS! |
| S14 | Customers | 2.2 | The customers like it. They would like to hear it again. | LIVING RECORDS! |
| S15 | Hear it once | 2.2 | In at one ear, out at the other. The woman with chips was not done listening. | Hear it once, |
| S16 | Heard | 2.2 | HEARD. | and let it die. |
| S17 | Please don't | 4.3 | There is a queue. Nobody has ever been told so clearly. | Please don't come on down! |
| S18 | All of them | 4.3 | Everybody who works here asks you not to come. | Please don't come on down! |
| S19 | Somebody hums | 2.2 | Mr. Noon has nothing in his head any more. There is still a little bit left in his moustache. | (mm mm mmm mm) |
| S20 | We do not hum | 2.2 | The music stops. So does he. "We do not hum." | Void: "We do not hum." |
| S21 | The classics | 4.3 | The classics. ONE HIT. ONCE. THE ONE ABOUT RAIN. FINAL ALBUM 4. | All our songs are classics here. |
| S22 | It isn't clear | 4.3 | So they say. There is nobody left who could check. | So they say. It isn't clear. |
| S23 | Nobody living | 4.3 | These are the people who could have told us. | No one living can recall |
| S24 | None at all | 4.3 | Here they all are. Nobody may listen to them. Vice Principal Void counts, and one is empty. | even one song. None at all. |
| S25 | Living | 1.2 | The chorus comes back. It gets as far as "Living". | LIVING... (scratch) |
| S26 | You have heard that one | 2.0 | "No. You have heard that one." | Void: "No. You have heard that one." |
| S27 | The chorus without the chorus | 3.2 | The band plays it anyway. The records know every word, and hold their mouths shut. | (the band, and nobody) |
| S28 | It was lovely | 4.3 | "It was lovely." A star comes loose. | Void: "It was lovely." |
| S29 | After closing | 4.3 | After closing time there is one jar with a ribbon on it. | I had one I loved the best. |
| S30 | Played it once | 4.3 | It is empty. It played it once. | Played it once, like all the rest. |
| S31 | All I know | 4.3 | The records are the audience. This is a big moment. | Now I'll sing you all I know: |
| S32 | This | 1.9 | It sings all it knows. Nothing comes out. It is very good. | (nothing) |
| S33 | The audience | 1.5 | There is not a dry eye in the house. | (nothing) |
| S34 | Beautiful | 2.0 | "Beautiful." | Void: "Beautiful." |
| S35 | And up | 1.1 | Back to work. | (drums) |
| S36 | A new one | 4.3 | This one is new. It is made of gold, and nobody has heard it yet. It cannot wait. | Here's a new one. Hold on tight. |
| S37 | Not here tonight | 4.3 | Everybody dances, because it is the last time. At the end of the counter somebody is waiting his turn. | It will not be here tonight. |
| S38 | Turn around | 4.3 | They turn around. It is what it says. | LIVING RECORDS, turn around! |
| S39 | Oh please | 4.3 | From the street. They mean it. | Please, oh please, don't come on down! |
| S40 | Once you have heard it | 2.2 | The gold one is having the best day of its life. It is also its last. A nose comes into the picture. | Once you've heard it, |
| S41 | It is gone | 2.2 | Vice Principal Void has its eyes closed. | it is gone. |
| S42 | So we do not sing a | 3.8 | The goat in the tie eats everything. CRUNCH. | So we do not sing a... (CRUNCH) |
| S43 | You have now heard this song | 3.2 | Nobody says anything. He chews. "You have now heard this song." | Void: "You have now heard this song." |
| S44 | Thank you for not coming | 4.6 | The sign in the door is turned round. CLOSED. "Thank you... for not coming." | Void: "Thank you... for not coming." |
| S45 | One left | 6.2 | Night. The goat opens his mouth. One song is still in there. Then the finger comes out of the dark and closes it. | The goat: "LIVING REC..."  LIVING RECORDS |
