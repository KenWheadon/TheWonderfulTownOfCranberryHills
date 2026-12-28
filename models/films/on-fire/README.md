# Final Form, the short

Mr. Finley smokes his fortieth cigarette of the day, then one last one, and catches fire for good. It is quite cozy.

Episode 20 in the [wiki](../../../wiki/README.md): [20. Fishheaded businessman on fire origin](https://www.youtube.com/watch?v=slitiXVGnZM&list=PLNmQumVO6xuE). Length 1:13.

## Set it up

```
python models/tools/setup_avatar_film.py on-fire
```

The tool prints the commands for one test picture. How these films work is in the [avatar film guide](../../AVATAR-FILMS.md).

- Code: [`film/`](film/). The shots are the functions at the end of [`film.py`](film/film.py)
- Storyboard, from the finished film: [storyboard.jpg](storyboard.jpg)
- Voices ([Kokoro](../../VOICES.md#voices-made-with-kokoro)): Mr. Finley `am_onyx`, the boss `bf_emma`, Dave `am_liam`, the woman on the roof `af_nova`
- Voice recordings: [`vo/`](vo/), one file per line, with words and lengths in [`lines.json`](vo/lines.json)
- Look tests and reference pictures: [`stills/`](stills/)

The whole film, from `workspace/on-fire`:

```
bash b.sh 3600          # seconds; repeat until ex/ has every picture
v/bin/python fxall.py 4       # fire, smoke and colour
v/bin/python audio.py
bash edit.sh film.mp4
```

## Script

*The on-fire film. The office. MR. FINLEY sits smoking beside a heaped ashtray.*

**BOSS:** Mister Finley. That's your fortieth today.

**FINLEY:** I'm a businessman.

*He signs a contract with his cigarette and burns a hole in it. He smokes three at once. He smokes with his head in the water cooler. DAVE waves the smoke away.*

**DAVE:** You know those are bad for you.

**FINLEY:** I've never felt better.

*The boss holds up a NO SMOKING sign.*

**BOSS:** No more smoking in this office.

**FINLEY:** One last one.

*He fills his whole mouth with cigarettes and inhales all of them. A pause.*

**FINLEY:** Huh.

*His head bursts into flame. Dave empties a fire extinguisher over him. The smoke clears. He is still burning.*

**DAVE:** Does it hurt?

**FINLEY:** No.

**FINLEY:** It's quite cozy.

*He puts out his cigarette.*

**FINLEY:** Okay. I quit.

**BOSS:** You are still on fire.

*He hands her the contract. It burns up on the way.*

**BOSS:** That was the only copy.

*Dave toasts a marshmallow over Finley's head.*

**FINLEY:** Stop that, Dave.

*The roof at dusk. Finley burns against the skyline. A WOMAN with an unlit cigarette comes over.*

**WOMAN:** Got a light?

**FINLEY:** That's how it starts.

*She looks at the cigarette and puts it away. Finley faces the city.*

**FINLEY:** It doesn't hurt.

**FINLEY:** I just miss having curtains.

*Title: FINAL FORM, starring Mr. Finley. Please don't smoke.*
