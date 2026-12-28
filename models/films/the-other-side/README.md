# The Other Side

Mr. Finley's office is right across the street. The traffic only stops for a chicken.

Episode 10 in the [wiki](../../../wiki/README.md): [10. Crossing streets af](https://www.youtube.com/watch?v=OsXQSTGPb9I&list=PLNmQumVO6xuE). Length 1:06.

## Set it up

```
python models/tools/setup_avatar_film.py the-other-side
```

The tool prints the commands for one test picture. How these films work is in the [avatar film guide](../../AVATAR-FILMS.md).

- Code: [`film/`](film/). The shots are the functions at the end of [`film.py`](film/film.py)
- Storyboard, from the finished film: [storyboard.jpg](storyboard.jpg)
- Voices ([Kokoro](../../VOICES.md#voices-made-with-kokoro)): Mr. Finley `am_onyx`, the old lady `bf_isabella`
- Voice recordings: [`vo/`](vo/), one file per line, with words and lengths in [`lines.json`](vo/lines.json)
- Look tests and reference pictures: [`stills/`](stills/)

The whole film, from `workspace/the-other-side`:

```
bash batch.sh 3600      # seconds; repeat until all pictures are there
v/bin/python audio.py
bash edit.sh film.mp4
```

## Script

*The street-crossing film. MR. FINLEY waits at a crosswalk with his briefcase. Cars tear past. Across the road is the sign BASS, PIKE & ROE.*

**FINLEY:** My office is right across the street.

*He puts one shoe over the kerb and takes it back.*

**FINLEY:** They're going a little fast.

*A road sign: SPEED LIMIT 25. YOUR SPEED 214.*

**FINLEY:** I'll just push the button.

*He pushes it. The red hand stays red. He holds out his briefcase. A car takes it, leaving him the handle.*

**FINLEY:** I needed that.

*An OLD LADY with a cane stops beside him.*

**OLD LADY:** You just go, dear.

*She strolls across untouched.*

**FINLEY:** Okay. My turn.

*He runs, and gets stuck in the middle with cars blurring past on both sides.*

**FINLEY:** This is worse.

*A white CHICKEN steps onto the crosswalk. Every car screeches to a stop.*

**FINLEY:** After you.

*He follows the chicken past a truck marked FRESH FISH, DELIVERED DAILY, and reaches the office door.*

**FINLEY:** Finally.

*A notice on the door: WE HAVE MOVED! We are now located directly across the street. He turns around. The traffic is roaring again.*

**FINLEY:** No.

*The chicken is already on its way back.*

**FINLEY:** Excuse me. Chicken?

*Title: THE OTHER SIDE, starring Mr. Finley*
