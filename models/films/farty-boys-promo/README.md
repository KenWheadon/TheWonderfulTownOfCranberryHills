# Farty Boys, the promo

Ten seconds. Come down to the Farty Boys. You can become a Farty Boy. Five people twerk in a pink car that bounces twenty storeys high.

A promo for [Farty Boys](../farty-boys/). Watch it here: [farty-boys-promo.mp4](farty-boys-promo.mp4), 0:10, 1280x720. Not published yet.

The idea and the promise are Ken's. The roof scene with Shrimp Detective, the floor numbers and the words on the picture are drafts for him to change.

## Set it up

```
python models/tools/setup_film.py farty-boys-promo
cd workspace/farty-boys-promo/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py), notes in [`film/README.md`](film/README.md)
- New here: the car, the numbered tower and the roof, all in [`party.py`](film/party.py)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Recordings: [`vo/`](vo/), one file per line. Word timings: [`words.json`](film/words.json)
- Motion capture clip (CMU): 77_02. Everything is danced by `moves.py`
- Poly Haven assets: the same as Farty Boys, and `setup_film.py` gets them

## Voices

All recorded with [Kokoro](../../VOICES.md#record-a-new-line), with the voices of the bonus video.

| Lines | Who | Words | Voice |
|---|---|---|---|
| `n1` | The noisy man | Come down to the Farty Boys! | `am_puck+am_fenrir` |
| `n2` | The noisy man | You can become a Farty Boy! | `am_puck+am_fenrir` |
| `n3` `n4` `n5` | The noisy man | Farty Boys! | `am_puck+am_fenrir` |
| `k3` `k4` `k5` | First officer | Farty Boys! | `am_eric` |
| `j3` `j4` `j5` | Second officer | Farty Boys! | `af_sky+bf_lily` |

## Credits

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The last shot has this line. The lettering is Luckiest Guy. Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | Come down | 2.0 | A pink car bounces outside the bank with five people twerking in it. "Come down to the Farty Boys!" |
| S02 | You can become one | 2.0 | He points at you while eight storeys go past behind him. "You can become a Farty Boy!" |
| S03 | Twenty storeys | 1.5 | From the gutter: the car farts, and goes up twenty storeys. |
| S04 | Twentieth floor | 2.5 | Shrimp Detective is getting some air on the roof. The car comes up behind him. "Farty Boys!" It goes down again. He says nothing. His tail does. |
| S05 | Farty Boys | 2.0 | It lands. Nobody has stopped twerking. "Farty Boys!" |
