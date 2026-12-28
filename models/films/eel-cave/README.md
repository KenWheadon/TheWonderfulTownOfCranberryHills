# Dry Eye Eel Cave

Dry Eye Eel and Mr. Finley walk into a cave and become part of it. Somewhere, a family has an empty chair.

Episode 40 in the [wiki](../../../wiki/README.md): [40. Cave diving](https://www.youtube.com/watch?v=Tb5S1oP4J_w&list=PLNmQumVO6xuE). Length 1:11.

## Set it up

```
python models/tools/setup_avatar_film.py eel-cave
```

The tool prints the commands for one test picture. How these films work is in the [avatar film guide](../../AVATAR-FILMS.md).

- Code: [`film/`](film/). The shots are the functions at the end of [`cv.py`](film/cv.py)
- Storyboard, from the finished film: [storyboard.jpg](storyboard.jpg)
- Voices ([Kokoro](../../VOICES.md#voices-made-with-kokoro)): Dry Eye Eel `bm_lewis`, Mr. Finley `am_onyx`, his children `af_nova` and `af_bella`
- Voice recordings: [`vo/`](vo/), one file per line, with words and lengths in [`lines.json`](vo/lines.json)
- Look tests and reference pictures: [`stills/`](stills/)

The whole film, from `workspace/eel-cave`:

```
bash b.sh               # repeat if you stopped it
v/bin/python fxall.py         # fire, smoke and colour
v/bin/python audio.py
bash edit.sh            # writes film.mp4
```

## Script

*A cave. DRY EYE EEL and MR. FINLEY walk in. Finley's fire lights the walls.*

**FINLEY:** Stay close. I'm the flashlight.

*A drop of water falls on the eel.*

**EEL:** Finally. Moisture.

**EEL:** Didn't help.

*Coloured crystals grow from the wall.*

**EEL:** Gummy bears.

**FINLEY:** Those are rocks.

*Crunch.*

**EEL:** Close enough.

*The eel's arm has turned to stone.*

**FINLEY:** You've got a little cave on you.

**EEL:** That's my arm.

*Rock is growing down Finley's sleeve too.*

**EEL:** You've got a stalactite.

**FINLEY:** This is my good suit.

*Their feet have joined the floor.*

**FINLEY:** I think we're becoming part of the cave.

**EEL:** I do feel roomier.

*His mouth opens, and a bat flies out.*

**EEL:** Excuse me.

*Stone climbs over him, and he swells. Outside, his giant stone head is now the mouth of a cave, with Finley standing in it.*

**EEL:** I'm Dry Eye Eel Cave.

**FINLEY:** Well. I'm spelunking now.

**FINLEY:** Good thing I don't have a family.

*A dining room in sight of the cave. A fish-headed family eats dinner beside an empty chair. Dad's portrait is on the wall.*

**FIRST CHILD:** I want Dad to finally come home.

*On the wall behind the other child: a drawing, MY DAD, with a question mark for a face.*

**SECOND CHILD:** He hasn't seen me since I was a baby.

*Back at the cave. The sign: DRY EYE EEL CAVE. No gummy bears beyond this point. (He checked.)*

**EEL:** Is there somebody in me?

**FINLEY:** Just me.
