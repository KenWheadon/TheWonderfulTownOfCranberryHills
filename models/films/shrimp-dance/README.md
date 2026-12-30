# The Shrimp Dance

Shrimp Detective tapes a poster over a sign at a bus stop and tries to start a dance craze. The calls of his dance are the things he shouts at suspects anyway, so everybody he stops joins in. Then the poster falls off, and the sign says NO LOITERING.

Not on the playlist yet. This is the first finished cut. Watch it here: [shrimp-dance.mp4](shrimp-dance.mp4), 1:26, 960x540.

## Set it up

```
python models/tools/setup_film.py shrimp-dance
cd workspace/shrimp-dance/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py)
- Script and the words of the song: [SCRIPT.md](SCRIPT.md)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line, and one per singer. `vo/master` has Shrimp Detective's lines as one recording, cut by [`cutvo.py`](film/cutvo.py)
- The clock that everything keeps time to: [`beats.py`](film/beats.py). 11 pictures a beat, about 131 beats a minute
- The song: [`song.py`](film/song.py) sings and shouts, [`songcheck.py`](film/songcheck.py) has two speech recognisers listen to it
- The steps, for any `Actor`: [`dance.py`](film/dance.py)
- The bus stop, the sign, the poster that comes off, the boombox and the manhole: [`place.py`](film/place.py)
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clip (CMU): 77_02
- No Poly Haven assets and no recorded sound effects: the set is made in code, and [`mix.py`](film/mix.py) makes every sound and all the music

## Voices

| Character | Lines | Voice |
|---|---|---|
| Shrimp Detective | `s_*` | ElevenLabs, Vane, `cymHWdiF8WjUCg6vvFxx` |
| Mr. Noon | `n1`, `n2` | Kokoro, half `am_fenrir`, half `am_onyx`, a little lower |
| Doreen | `d_thanks`, `d_song` | Kokoro, half `af_sarah`, half `af_kore`; a little lower when she speaks |
| Cheeto Clown, singing | `c_song` | Kokoro, half `am_adam`, half `am_puck` |
| Pig Man, singing | `p_song` | Kokoro, half `am_eric`, half `am_liam` |
| Manhole Man, singing | `m_song` | Kokoro, half `am_onyx`, half `am_santa` |
| Eye Witness, singing | `w_song` | Kokoro, half `af_nicole`, half `am_puck` |
| The mime | | None. He sings every word and nothing comes out |
| Blind Cyclops | | None. It comes out as pastrami |

## Credits

On the end card:

- Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.
- People: MakeHuman (CC0). Animals: maxliebscher, animaJS (MIT).

Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

29 shots. From S04 to S27 every shot is a whole number of beats long.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | One poster | 3.6 | A bus stop. Mr. Noon, who has a clock for a head, waits for the bus. Shrimp Detective tapes up a poster, over a sign. |
| S02 | Everybody welcome | 2.2 | The poster: THE SHRIMP DANCE. EVERYBODY WELCOME. Something red looks out from behind it. Nobody mentions it. |
| S03 | This is the Shrimp Dance | 3.4 | He presses PLAY. A very cheap drum machine starts. "This... is the Shrimp Dance." |
| S04 | Hands up. Get down. | 3.7 | The song starts. He says the steps, does the steps, and leaves a gap for everybody to say them back. Nobody does. "Hands up." ... "Get down." |
| S05 | Little legs. Step back. | 3.7 | "Little legs." ... "Step back." He steps back. There is still nobody there. |
| S06 | That's your part | 3.7 | He turns to the only audience he has. "That's your part." Mr. Noon: "I'm waiting for the bus." |
| S07 | The music leaves | 1.8 | The boombox slides out of the picture by itself. Under it is the Snail, who is a boombox now. Shrimp Detective has to go where the music goes. |
| S08 | Hands up | 3.7 | Cheeto Clown, with a snack and a guilty conscience. "Hands up." Up go his hands. And the Cheetos. "Hands up!" It is catching. |
| S09 | Get down | 3.7 | Doreen from the diner. "Get down." She gets down. Something flies over her head. It is Sushi Man, who cannot fly, and will tell you so. "Get down!" |
| S10 | Little legs | 3.7 | Pig Man. "Little legs." He looks at his legs. He has two. POP. "Little legs!" |
| S11 | Step back | 3.7 | The blind Cyclops, one step from an open manhole. "Step back." He steps back. That is a dance step and also his life. He would like to sing along, but it comes out as pastrami. |
| S12 | He lives here | 1.8 | Out of the hole comes Manhole Man, with the lid on. "Step back!" That makes five. |
| S13 | Do the shrimp dance | 3.7 | The chorus. "Shrimp, shrimp, do the shrimp dance!" Five people, down the middle of the street. |
| S14 | Nowhere to go | 1.8 | "Nowhere to go..." Trench coat shoes, clown shoes, flip-flops, and a great many small trotters. |
| S15 | Nowhere to be | 1.8 | "...nowhere to be!" Eye Witness has seen it. The mime sings every word, and not a sound comes out. |
| S16 | A troupe | 3.7 | Seven people and one snail, in a line, through the middle of town. "Shrimp, shrimp, do the shrimp dance!" |
| S17 | Stand around with me | 3.7 | Back at the bus stop, with everybody. "Stand around with me!" They do. Mr. Noon has not moved. It is ten to five. |
| S18 | All together | 3.7 | "Hands up!" "Hands up!" "Get down!" "Get down!" Every one of them, on the beat. |
| S19 | They know the words | 1.8 | "Little legs! Little legs!" He did not even have to say it. "They know the words." |
| S20 | Step back! | 1.8 | "STEP BACK!" Eight people land at the same moment. The pole shakes. |
| S21 | Thank you | 2.8 | The tape lets go. The poster comes off. NO LOITERING. THANK YOU. |
| S22 | Oh no | 2.8 | He reads it. Behind him they are still singing "nowhere to go, nowhere to be". "Oh no." |
| S23 | Move along | 1.8 | He tries to clear the area. "Move along!" They love it. A new verse. "MOVE ALONG!" |
| S24 | Not in the song | 2.8 | "That's not in the song!" "NOT IN THE SONG!" It is now. |
| S25 | Sorry | 1.8 | He has no choice. "Sorry!" BANG. "Sorry!" they sing, a little thinner. BANG. BANG. |
| S26 | Loitering | 1.8 | From behind them: his face, and what is left of the back row. "Loitering!" BANG. "Loitering!" BANG. BANG. |
| S27 | Lovely footwork | 3.2 | One left. Doreen, still going, all alone. "Lovely footwork." "Thank you, hon." BANG. |
| S28 | Me too | 5.6 | The gun swings round to Mr. Noon. "I'm waiting for the bus." It is true, and it is legal. Shrimp Detective looks at the sign, then at himself, standing there. He sits down. "Me too." |
| S29 | The Shrimp Dance | 3.4 | The title, written in spaghetti. |
