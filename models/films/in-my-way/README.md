# In My Way

Mr. Finley commutes by go-kart. There are people in his way.

Episode 21 in the [wiki](../../../wiki/README.md): [21. In my way](https://www.youtube.com/watch?v=kT6c1O0o1p8&list=PLNmQumVO6xuE). Length 1:05.

## Set it up

```
python models/tools/setup_avatar_film.py in-my-way
```

The tool prints the commands for one test picture. How these films work is in the [avatar film guide](../../AVATAR-FILMS.md).

- Code: [`film/`](film/). The shots are the functions at the end of [`film.py`](film/film.py)
- Storyboard, from the finished film: [storyboard.jpg](storyboard.jpg)
- Voices ([Kokoro](../../VOICES.md#voices-made-with-kokoro)): Mr. Finley `am_onyx`, the boss `bf_emma`, Dave `am_liam`, the passenger `af_nova`, announcements `af_kore`, people who get hit `am_puck`, `af_bella`, `am_michael`, `bm_george`, `af_sarah`, `am_echo`
- Voice recordings: [`vo/`](vo/), one file per line, with words and lengths in [`lines.json`](vo/lines.json)
- Look tests and reference pictures: [`stills/`](stills/)

The whole film, from `workspace/in-my-way`:

```
bash b.sh 3600          # seconds; repeat until ex/ has every picture
v/bin/python fxloop.py        # fire, smoke, blur and colour
v/bin/python audio.py
bash edit.sh film.mp4
```

## Script

*A calm subway concourse at sunrise. MR. FINLEY, on fire and smoking, roars in on a red go-kart, number 40.*

**FINLEY:** Oh my goodness! Get out of here!

*He smokes furiously. Commuters fly. He tips over the edge and drives down the escalator.*

**FINLEY:** You're in my way!

*Throughout, the people he hits cry out: "Hey!" "Whoa!" "Ow!" "Not again!" "Oh, dear." DAVE stands lower on the escalator with a coffee.*

**DAVE:** Morning, Mister Finley.

*The kart hits him.*

**DAVE:** My coffee!

*The kart sails onto the platform.*

**FINLEY:** Oh my goodness! Who put all these people here?

*He smokes harder. He bowls through a neat triangle of commuters like pins, then through the train doors.*

**ANNOUNCER:** Stand clear of the closing doors.

*Inside, passengers hold the rails and pretend not to look.*

**ANNOUNCER:** Smoking is not permitted on this train.

**PASSENGER:** Sir. You're on fire.

**FINLEY:** You're in my way.

*He drives down the aisle with a man on the bonnet.*

**FINLEY:** Get out of here! Get out of here!

*Now he drives up an escalator that runs down. The kart strains and goes nowhere.*

**FINLEY:** Oh my goodness! It's going the wrong way!

*Dave glides past on the other side.*

**DAVE:** Morning, Mister Finley.

*Finley fills his mouth with cigarettes and inhales. The kart takes off like a rocket and flies out at the top. It stops in front of his BOSS.*

**BOSS:** Mister Finley. You're late.

*Behind him, the concourse is covered in groaning people.*

**FINLEY:** There were people in my way.

*A pause. She does not move.*

**FINLEY:** Now you're in my way.

*Crash. Title: IN MY WAY, starring Mr. Finley*
