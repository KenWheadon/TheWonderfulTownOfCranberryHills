# Goose Toothpaste

Out of toothpaste, the Tracksuit Crab shows his children the old way: you use the goose.

Episode 29 in the [wiki](../../../wiki/README.md): [29. Goosepaste](https://www.youtube.com/watch?v=uSWuVsNTnBY&list=PLNmQumVO6xuE). Length 1:00.

## Set it up

```
python models/tools/setup_avatar_film.py goose-toothpaste
```

The tool prints the commands for one test picture. How these films work is in the [avatar film guide](../../AVATAR-FILMS.md).

- Code: [`film/`](film/). The shots are the functions at the end of [`film.py`](film/film.py)
- Storyboard, from the finished film: [storyboard.jpg](storyboard.jpg)
- Voices ([Kokoro](../../VOICES.md#voices-made-with-kokoro)): The crab `bm_lewis`, the teen `bm_daniel`, the four-year-old `bf_lily`
- Voice recordings: [`vo/`](vo/), one file per line, with words and lengths in [`lines.json`](vo/lines.json)
- Look tests and reference pictures: [`stills/`](stills/)

The whole film, from `workspace/goose-toothpaste/s`:

```
bash go.sh 3600         # seconds, in the background; repeat until all pictures are there
../v/bin/python audio.py
bash edit.sh
```

## Script

*The crab kitchen. The TRACKSUIT CRAB squeezes an empty tube of toothpaste.*

**CRAB:** Kids. We're out of toothpaste.

**TEEN:** So buy some.

**CRAB:** No. In times of need... we use the goose.

*A pond at sunset. A GOOSE. A sign: PLEASE DO NOT SQUEEZE THE GEESE.*

**CRAB:** Few people know this. A goose is full of toothpaste.

*The goose looks at them.*

**TEEN:** Dad. That's not a thing.

**CRAB:** Step one. Be polite. Good evening, madam.

*He bows.*

**CRAB:** Step two. A gentle tickle.

*Something travels up the goose's neck. Striped toothpaste curls neatly onto his brush.*

**CRAB:** There. Naturally occurring.

**TEEN:** It has stripes?

**CRAB:** Now you try. Gently.

**FOUR-YEAR-OLD:** Tickle tickle tickle!

*The goose fires a jet of toothpaste over Dad. He stands there, covered.*

**CRAB:** That's the extra whitening.

**FOUR-YEAR-OLD:** I did it!

*The goose smiles. It has a full set of gleaming teeth.*

**TEEN:** Why does it have teeth?

**CRAB:** Because it brushes.
