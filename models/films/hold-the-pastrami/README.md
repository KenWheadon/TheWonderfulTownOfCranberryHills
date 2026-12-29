# Hold the Pastrami

The blind Cyclops goes to Sushi Man's bar and politely asks him to hold the pastrami, but his words come out as pastrami. Sushi Man takes them as ingredients. His sushi changes whoever eats it, so one customer is now a goat, and he would like his car keys.

Not on the playlist yet. This is the first finished cut. Watch it here: [hold-the-pastrami.mp4](hold-the-pastrami.mp4), 1:25, 960x540.

## Set it up

```
python models/tools/setup_film.py hold-the-pastrami
cd workspace/hold-the-pastrami/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py)
- Script: [SCRIPT.md](SCRIPT.md)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line. `vo/raw` has three lines as they were before [`clearer.py`](film/clearer.py). `s9` is not used
- Word timings for lip sync: [`words.json`](film/words.json)
- Notes from the build: [`film/README.md`](film/README.md)
- The sushi bar from Omakase with a long counter, the sushi, the salmon, the goat, his keys and his car: [`bar.py`](film/bar.py)
- Motion capture clips (CMU): 17_08, 77_02, 80_02
- Poly Haven assets, the same as in Omakase: wooden_cutting_board, wooden_stool_01, clay_plaster, dark_wooden_planks, hinoki_planks, japanese_cedar_planks
- No recorded sound effects: [`mix.py`](film/mix.py) makes every sound and all the music

## Voices

| Character | Lines | Voice |
|---|---|---|
| Sushi Man | `s1` to `s10` | ElevenLabs, Taro, `ytNLoGZJqcxJdw5TwXea` |
| The businessman, later the goat | `g1`, `g2` | Kokoro, `bm_george` |
| Blind Cyclops | | None. His lines are subtitles in brackets, and a bassoon plays along |

## Credits

On the end card:

- Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.
- People: MakeHuman (CC0). Animals: maxliebscher, animaJS (MIT). Car: "Car Concept", Khronos glTF Sample Assets (CC BY 4.0).

Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

23 shots. S13 was cut in two, so there is an S13B.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | One salmon | 4.4 | A quiet standing sushi bar, late. A businessman looks at his salmon. "Is it good?" "Yes." On the wall: PLEASE NOTE, CUSTOMERS MAY CHANGE. |
| S02 | I drove here | 5.0 | He eats it. Poof. He is a goat in a tie. "I drove here." |
| S03 | Table for one | 4.4 | The blind Cyclops ducks in under the door, tapping his cane. "Welcome." |
| S04 | A simple order | 4.8 | He knows exactly what he wants, and he asks nicely. Then he takes a breath. |
| S05 | He holds the pastrami | 3.0 | Out comes pastrami. And nutmeg. Sushi Man holds it. |
| S06 | With nutmeg | 4.6 | He looks at it with respect. "Pastrami." A nutmeg bounces off his headband. "With nutmeg." |
| S07 | The knife | 1.6 | The blade is a blur. |
| S08 | Order up | 2.4 | Two perfect pieces of pastrami sushi. "Order up." |
| S09 | So sorry | 4.4 | He sniffs. It is not salmon. He would hate to be any trouble. |
| S10 | More pastrami | 3.4 | Twice as much. "More pastrami." |
| S11 | Perhaps less | 2.7 | "Perhaps less pastrami?" No. |
| S12 | Please | 2.5 | "Please." The goat has got hold of his car keys. |
| S13 | A full counter | 1.9 | The counter is full. There is a boat. |
| S13B | So much pastrami | 4.0 | He puts the last piece on top. "So... much pastrami." |
| S14 | To be polite | 5.0 | He is a polite man. He eats one. Everybody watches. Poof. |
| S15 | Exactly the same | 4.4 | The smoke clears. He feels for horns. He feels for a beak. He is exactly the same. |
| S16 | Hm | 1.7 | Sushi Man and the duck look at him. This has never happened. |
| S17 | Thank you anyway | 3.3 | He is not one to complain. |
| S18 | Not pastrami | 2.6 | What comes out is a salmon. A whole one. In slow motion. |
| S19 | Salmon | 3.1 | It lands across his hand. He looks at it with respect. "Salmon." |
| S20 | What he ordered | 1.7 | Two pieces of salmon sushi. |
| S21 | Just one thing | 5.4 | He smells salmon at last. Behind him a goat drives home. He has just one more question. |
| S22 | No nutmeg | 4.9 | SLAP. A whole salmon, right across the face. He thinks about it. "Hm. No nutmeg." |
