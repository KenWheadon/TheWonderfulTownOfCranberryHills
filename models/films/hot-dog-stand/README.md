# Hot dog stand, a commercial: Mustard Fixes It

Twenty seconds. The hot dog vendor from [Second Opinion](../second-opinion/) says that mustard fixes everything: a flat tire, and Pig Man's broken heart. Then he runs it down his six foot dog, which is Shrimp Detective.

Watch it: [hot-dog-stand-commercial.mp4](hot-dog-stand-commercial.mp4), 0:20, 1280x720. Not published yet. It ends on Volume 1. The [storyboard](storyboard.jpg) is the one approved, before shot lengths and the camera in "Flat tire?" changed.

- **Shrimp Detective's entrance:** he is the hot dog in the six foot bun. This one is used up.
- **Last line:** "Assault with mustard. Fix that."
- **What lands on the spaghetti:** the vendor's paper hat.

## Set it up

```
python models/tools/setup_film.py hot-dog-stand
cd workspace/hot-dog-stand/film
python film.py board --shot S01
python film.py draft --shot S01 --res 1280x720 --out ../out/hd
```

Then `python mix.py ../out/mix.wav` and `./join.sh`. The new set and props are in [`film/hotdog.py`](film/hotdog.py), the shots in [`film/shots.py`](film/shots.py). Rendered without the Poly Haven downloads. Motion capture clip (CMU): 77_02.

## Voices

Kokoro for both, made on this computer. The ElevenLabs voices in `voices.json` were not used. The vendor is `am_eric+bm_lewis`, shouted by [`film/shout.py`](film/shout.py). Shrimp Detective's line (`s1`) was made with `record_line.py --character "Shrimp Detective"`. Nobody had listened to the lines or the mix when this was added.

## Credits

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The book picture has this line. Lettering: Luckiest Guy (Apache 2.0). `film/cover-front.png` is the book's cover, all rights reserved. The rest is in [CREDITS.md](../../CREDITS.md).
