# Lunch Run

Pig Man wants a sandwich that is only on sale today, so he collects one at full speed on his tandem. Then he finds out what the ham is. A sequel to [Tandem](../tandem/), from the creator's own script.

Not on the playlist yet. Watch it here: [lunch-run.mp4](lunch-run.mp4), 0:51, 768x432. The creator has not given notes on it yet.

## Set it up

```
python models/tools/setup_film.py lunch-run
cd workspace/lunch-run/film
python film.py board --shot S01
```

- Code: [`film/`](film/), with the shot list, one function per shot, in [`film.py`](film/film.py)
- Storyboard, made from the finished pictures: [storyboard.jpg](storyboard.jpg)
- Script: the [shot table](#shots) below has every line
- Voice recordings: [`vo/`](vo/), one file per line. The whole takes, with the versions that were not used, are in [`vo/raw/`](vo/raw/)
- Word timings for lip sync: [`words.json`](film/words.json)
- Notes from the build: [`film/README.md`](film/README.md)
- The street, the shops and the rugs that get yanked: [`town.py`](film/town.py). The country road, trees, sky and billboard: [`lrset.py`](film/lrset.py). The second pig head: `pig_head()` in [`folk.py`](film/folk.py)
- No Poly Haven downloads and no motion capture. The few textures are in [`dl/`](dl/)

## Voices

All ElevenLabs. See [VOICES.md](../../VOICES.md#voices-made-with-elevenlabs).

| Character | Lines | Voice | Voice id |
|---|---|---|---|
| Pig Man | `p1` to `p11` | Quibble, the same as always | `8BzjalMgEzfm9kp80AYY` |
| His second head | `v1` | Quibble, tired | `8BzjalMgEzfm9kp80AYY` |
| The duck | `d1` | Jacob L. - Gritty Mobster, the voice of Denise's bottom duck | `HL5gV63zyFQqj0CXhajI` |

## Credits

Nothing for the end card, and the film has none: the script ends on a cut to black. Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

19 shots, in the order of the film, then one second of black. There is no S06.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | Five miles to a sandwich | 2.7 | A country road. Pig Man, on his tandem, finds a billboard: a sandwich, today only. Title. |
| S02 | Today only! | 3.1 | "SANDWICH! TODAY ONLY!" |
| S03 | POP | 2.9 | POP. Two more legs. All four feet find the pedals and he takes off. |
| S04 | Woo-hoo-hoo! | 2.5 | "Woo-hoo-hoo!" Two seats, four legs, one pig. |
| S05 | Bread! | 2.9 | Without stopping he yanks two toast-colored rugs out from under the Cheeto Clown. "BREAD!" |
| S07 | Bread! | 2.5 | He takes the lid clean off Manhole Man. "BREAD!" |
| S08 | Mustard! | 2.3 | He snatches a duck. "MUSTARD!" |
| S09 | It all piles up | 2.6 | Rugs, lid and duck pile up on the back seat. The bike wobbles. |
| S10 | The duck has a question | 2.4 | The duck, at full speed: "Where's the meat?" |
| S11 | He looks at the duck. He looks at himself. | 2.3 | Pig Man looks at the duck. He looks at himself. |
| S12 | Screech | 1.1 | The brakes screech. |
| S13 | I'm the ham! | 3.4 | "OHHH. I'm the ham!" |
| S14 | In he goes | 2.3 | He dives between the rugs. His back legs keep pedaling. |
| S15 | Pig sandwich, downhill | 2.9 | A pig sandwich flies downhill through the middle of town. |
| S16 | Past the sandwich shop | 2.2 | Past the sandwich shop, while Granny and the gym guy watch. Nobody can stop him now, him included. |
| S17 | He can't eat it | 2.6 | He tries to take a bite. He can't, because he is in it. |
| S18 | POP again | 2.9 | "HNNNGH!" POP. A second head. |
| S19 | Two me! | 2.8 | "One sandwich. TWO me!" |
| S20 | I'm vegetarian | 3.5 | The new head looks at the sandwich. "I'm vegetarian." Cut to black. |
