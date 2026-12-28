# Burger Crash

Burgers are worth nothing now, so Mr. Finley feeds them to a puddle to get an eel out of it.

Episode 24 in the [wiki](../../../wiki/README.md): [24. Crispy burgers](https://www.youtube.com/watch?v=HvDw3Sgr8QU&list=PLNmQumVO6xuE). Length 1:06.

## Set it up

```
python models/tools/setup_avatar_film.py burger-crash
```

The tool prints the commands for one test picture. How these films work is in the [avatar film guide](../../AVATAR-FILMS.md).

- Code: [`film/`](film/). The shots are the functions at the end of [`film.py`](film/film.py)
- Storyboard, from the finished film: [storyboard.jpg](storyboard.jpg)
- Voices ([Kokoro](../../VOICES.md#voices-made-with-kokoro)): Mr. Finley `am_onyx`, Dry Eye Eel and the crab `bm_lewis` at two pitches
- Voice recordings: [`vo/`](vo/), one file per line, with words and lengths in [`lines.json`](vo/lines.json)
- Look tests and reference pictures: [`stills/`](stills/)

The whole film, from `workspace/burger-crash`:

```
bash go.sh              # runs until every picture is there
v/bin/python fxall.py 9000    # fire, smoke and colour; seconds
v/bin/python audio.py
mkdir -p pg; bash fin.sh   # writes pg/burger-crash.mp4
```

## Script

*The gummy room. The CRAB is still a puddle.*

**CRAB:** Still gummies... mine.

*The door opens. MR. FINLEY, on fire, smoking.*

**FINLEY:** You're a puddle.

**CRAB:** Gummies mine.

**FINLEY:** I heard you ate an eel.

**CRAB:** Aye. Eel.

*Finley lifts two bags marked BURGER CRASH.*

**FINLEY:** Let's do lunch.

**FINLEY:** The burger place crashed out. So it's all basically free.

*The restaurant's sign: WE CRASHED OUT. EVERYTHING BASICALLY FREE (please). He pours in the fries.*

**CRAB:** Aye! Burgers!

*The burgers follow. Then Finley salts him, and keeps salting.*

**CRAB:** Too salty!

*The puddle rumbles. DRY EYE EEL rises out of it, a burger on his head.*

**EEL:** Thank goodness for the burgers.

**EEL:** I knew there was a use for them.

*He checks his phone. MORAY BANK, balance $0.00.*

**EEL:** Zero.

**FINLEY:** That's rough.

*The restaurant kitchen. The eel stands in the deep fryer. The crab watches from a mop bucket.*

**EEL:** Might as well be crispy.

*He sinks under the oil. They wait. He comes up golden all over.*

**EEL:** Crispy.

**FINLEY:** Good lunch.

*In the bucket, fries float on the puddle.*

**CRAB:** Fries... mine.
