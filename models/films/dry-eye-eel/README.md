# Dry Eye Eel

Dry Eye Eel introduces himself. He is looking for gummy bears.

Episode 27 in the [wiki](../../../wiki/README.md): [27. Dry eye eel](https://www.youtube.com/watch?v=ghmrZEKvfZ0&list=PLNmQumVO6xuE). Length 1:06.

## Set it up

```
python models/tools/setup_avatar_film.py dry-eye-eel
```

The tool prints the commands for one test picture. How these films work is in the [avatar film guide](../../AVATAR-FILMS.md).

- Code: [`film/`](film/). The shots are the functions at the end of [`film.py`](film/film.py)
- Storyboard, from the finished film: [storyboard.jpg](storyboard.jpg)
- Voices ([Kokoro](../../VOICES.md#voices-made-with-kokoro)): Dry Eye Eel `bm_lewis`, slowed a little; the shopkeeper `af_kore`
- Voice recordings: [`vo/`](vo/), one file per line, with words and lengths in [`lines.json`](vo/lines.json)
- Look tests and reference pictures: [`stills/`](stills/)

The whole film, from `workspace/dry-eye-eel`:

```
bash batch.sh 3600      # seconds; repeat until all pictures are there
v/bin/python audio.py
bash edit.sh film.mp4
```

## Script

*A city pavement. A moray eel in a red tracksuit walks up to the camera. This is DRY EYE EEL.*

**EEL:** I'm Dry Eye Eel.

**EEL:** I'm very dry.

*Extreme close-up of one crusty yellow eye.*

**EEL:** These are my eyes.

*He zips up his top.*

**EEL:** This is my tracksuit.

*He lifts his head and sniffs.*

**EEL:** Gummy bear.

*He tracks the scent, nose along the ground, and puts his head in a bin.*

**EEL:** No.

*He finds a traffic cone.*

**EEL:** Gummy bear.

*He bites off the top and chews.*

**EEL:** Close enough.

*A shop.*

**EEL:** Gummy bears, please.

**SHOPKEEPER:** We're out.

*A sign on the hook: GUMMY BEARS SOLD OUT. He eyes the counter bell. The bell is gone.*

**SHOPKEEPER:** That's a bell.

**EEL:** It's chewy.

*A bench. Something orange drops from his eye into his hand.*

**EEL:** Gummy bear?

*He eats it.*

**EEL:** Salty.

**EEL:** Sometimes there aren't any. So I just think about one.

*A perfect red gummy bear turns slowly in the dark. Eyes closed, he bites the air.*

**EEL:** Cherry.

*He walks away. A huge green gummy bear is stuck to his back. He stops and sniffs.*

**EEL:** Gummy bear?

*He looks around.*

**EEL:** No.

*He walks on. Title: DRY EYE EEL. There often aren't any.*
