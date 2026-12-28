# The Gummy Hoard

There is no food, says the Tracksuit Crab. There is a back room full of gummies, and it is all his.

Episode 23 in the [wiki](../../../wiki/README.md): [23. No more food](https://www.youtube.com/watch?v=PWGRGbmx8h4&list=PLNmQumVO6xuE). Length 1:13.

## Set it up

```
python models/tools/setup_avatar_film.py gummy-hoard
```

The tool prints the commands for one test picture. How these films work is in the [avatar film guide](../../AVATAR-FILMS.md).

- Code: [`film/`](film/). The shots are the functions at the end of [`film.py`](film/film.py)
- Storyboard, from the finished film: [storyboard.jpg](storyboard.jpg)
- Voices ([Kokoro](../../VOICES.md#voices-made-with-kokoro)): The crab `bm_lewis`, his wife `bf_isabella`, the teen `bm_daniel`, the four-year-old `bf_lily`
- Voice recordings: [`vo/`](vo/), one file per line, with words and lengths in [`lines.json`](vo/lines.json)
- Look tests and reference pictures: [`stills/`](stills/)

The whole film, from `workspace/gummy-hoard/s`:

```
bash go.sh 3600         # seconds; repeat until all pictures are there
../v/bin/python audio.py
cd ..; ffmpeg -framerate 24 -i fr/%05d.jpg -i mix.wav -pix_fmt yuv420p -crf 18 -c:a aac -b:a 192k -shortest film.mp4
```

## Script

*A bare kitchen. A sign reads LIVE LAUGH CLAW. The TRACKSUIT CRAB addresses his family: his WIFE in pearls, his TEEN and his FOUR-YEAR-OLD.*

**CRAB:** Family. I got bad news.

*He opens an empty fridge.*

**CRAB:** There's no food.

**WIFE:** None?

**CRAB:** None. I looked everywhere.

*A red gummy bear is stuck to his sleeve.*

**TEEN:** What's that on your sleeve?

**CRAB:** Lint.

*He eats it.*

**FOUR-YEAR-OLD:** What are we gonna eat?

**CRAB:** Unfortunately, you're all just gonna have to fend for yourselves.

**FOUR-YEAR-OLD:** I'm four.

**CRAB:** Then you've had four years to prepare.

*He heads for the door.*

**CRAB:** I'll be in the back room. Being sad.

*The back room, dark. A sign on the wall: NOTHING IN HERE.*

**CRAB:** Except...

*The light comes on. Mountains of gummy bears.*

**CRAB:** the gummy hoard is all mine!

*He stuffs his mouth.*

**CRAB:** Aye, gummies.

*The gummies begin to stick to him.*

**CRAB:** Hey. Off. Get off.

*They cover him.*

**CRAB:** That's too many gummies.

**CRAB:** Oh no.

*He melts into a puddle, tracksuit and all. The family opens the door.*

**FOUR-YEAR-OLD:** Dad?

**TEEN:** Is that soup?

*Two eyes and a mouth float in the puddle.*

**CRAB (as a puddle):** Still gummies... mine.
