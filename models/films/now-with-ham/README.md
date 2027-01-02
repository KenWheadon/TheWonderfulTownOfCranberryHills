# Now with Ham, a commercial

Twenty seconds at Chez Bernard, and the first commercial that is a song. Noodles flop. Ham does not. So Bernard has crossed out SPAGHETTI on the board, and Gold Suit Man, who is made of ham, gives an arm and a leg for the show. The follow spot finds the only guest. He ordered spaghetti.

A commercial for Shrimp Detective Volume 3, and for Chez Bernard, the restaurant in the volume's bonus comic [Floppy Business](../../manga/source/filmfl/). The idea is Ken's: the owner, Gold Suit Man, and the leg that turns back into spaghetti while the owner shouts no. The words and the tune are drafts by Claude for Ken to change. The storyboard was approved on Jan 2, 2027. How commercials are made: [the commercial guide](../../../COMMERCIAL-GUIDE.md).

Watch it here: [now-with-ham.mp4](now-with-ham.mp4), 0:20, 1280x720. It is not published yet.

## The song

> **Bernard:** Chez Bernard! Now with HAM!
> Noodles flop! *(a sad trombone)* Ham does not! *(KLONK)*
>
> **Gold Suit Man:** Business is good!
>
> **Bernard:** Arm or leg! Cold or hot!
> Ham will never, never FLOOOP!
>
> *(The spotlight slides. The music stops.)*
>
> **Shrimp Detective:** No spaghetti. That's a crime. *(BANG)*
>
> **Bernard**, on the last chord: NOOOOOO!
>
> **Shrimp Detective:** Now with spaghetti.

## Set it up

```
python models/tools/setup_film.py now-with-ham
cd workspace/now-with-ham/film
python film.py board --shot S01
```

- Code: [`film/`](film/). The shot list is [`shots.py`](film/shots.py), the restaurant and the people [`place.py`](film/place.py)
- Storyboard: [storyboard.jpg](storyboard.jpg), with the pictures and times of the finished film
- Voice recordings: [`vo/`](vo/), and [`src/`](src/), the ElevenLabs recording that Shrimp Detective was cut from
- Word timings: [`words.json`](film/words.json)
- The clock: [`beats.py`](film/beats.py). 11 pictures to a beat, about 131 beats a minute. Shots 1 to 7 are whole beats long
- The song: [`song.py`](film/song.py), sung with [`singer.py`](film/singer.py). The band and every sound: [`mix.py`](film/mix.py), no sound files
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clip (CMU): 77_02 for standing

Two speech recognisers understand the lines in the finished mix, but nobody had listened to it when it was put here.

## Lore

- Bernard, his hat and "ham does not flop" are from Floppy Business. This is his first time in color and his first voice. He sings everything he says.
- The room is the restaurant from [Duck Machine](../duck-machine/).
- Gold Suit Man only ever says one thing, here too. He loses an arm and a leg and is never sorry. Nobody shoots him: what Shrimp Detective shoots is the loose leg.
- Shrimp Detective's entrance: he is the only guest, at the back in the dark with his hat down, in every shot that shows his table. Bernard brings it on himself by putting the shoe on his plate.
- What is left on the book shot: the shoe, in the spaghetti.

## Voices

| Line | Who | Words | Voice |
|---|---|---|---|
| `b_song`, `b_no` | Bernard | everything he sings | Kokoro, `bm_daniel+am_fenrir`, sung |
| `k_business` | Gold Suit Man | Business is good! | ElevenLabs, his recording `p6` from [Business Is Good](../business-is-good/) |
| `s_nospag` | Shrimp Detective | No spaghetti. | ElevenLabs, Vane |
| `s_crime` | Shrimp Detective | That's a crime. | ElevenLabs, Vane |
| `s_nowspag` | Shrimp Detective | Now with spaghetti. | ElevenLabs, Vane |

The prompt, model `eleven_v4`, one take with every line in it twice: `[dry, tired, deadpan] No spaghetti. [pause] That's a crime. [long pause] [flat, quietly satisfied] Now with spaghetti.`

## Shots

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | Chez Bernard! | 1.8 | Dark. A spotlight hits Bernard, who owns the place and takes it very seriously. On the next beat Gold Suit Man pops out from behind him. |
| S02 | Noodles flop! | 0.9 | One noodle, straight up. It gives up, all by itself. He has lost a lot of money on these. |
| S03 | Ham does not! | 0.9 | KLONK. Gold Suit Man takes off his own arm and plants it on the table. It stands. He is made of ham. |
| S04 | Business is good! | 1.8 | He has one arm left and could not be happier. He waves with it. So does the other one, on the table. His teeth go TING. |
| S05 | Arm or leg! Cold or hot! | 1.8 | The big dance number. They kick. On the second kick his leg comes off and flies at the camera. He does not mind. |
| S06 | Never, never | 1.8 | Bernard waltzes off with the leg, cheek to ham. Behind them, what is left of Gold Suit Man hops along. |
| S07 | FLOP! | 1.8 | He dips the leg across the nearest table for the big last note. The spotlight follows the shoe... and finds the only guest. The music stops. |
| S08 | No spaghetti | 2.5 | Shrimp Detective, with a napkin in his collar and a shoe on his plate. The camera stands still for the first time. The gun comes up. Click. |
| S09 | Now it flops | 1.5 | BANG. He shoots the ham, not the man. The leg turns back into spaghetti in the owner's arms. |
| S10 | NOOOOO! | 1.7 | The band comes back for one huge last chord. Bernard sings it. |
| S11 | Now with spaghetti | 1.6 | He twirls a forkful off his plate. Dinner. |
| S12 | The book | 2.2 | Volume 3, next to the spaghetti. Gold Suit Man hops up, sees what became of his leg, and grins at us. TING. |

## Credits

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The last shot has this line. The words on the picture are set in Luckiest Guy (Apache 2.0, [licence](../../licenses/font-luckiestguy-Apache-2.0.txt)). `film/cover-3.png` is the cover of Volume 3, which is all rights reserved like the book. Everything else is in [CREDITS.md](../../CREDITS.md).
