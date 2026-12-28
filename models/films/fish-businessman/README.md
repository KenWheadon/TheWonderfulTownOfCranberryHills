# Fish-Headed Businessman

Mr. Finley has to sign a contract by five. No pen survives him.

Episode 9 in the [wiki](../../../wiki/README.md): [9. Pen time](https://www.youtube.com/watch?v=lsVLCLDEaQ8&list=PLNmQumVO6xuE). Length 1:10.

## Set it up

```
python models/tools/setup_avatar_film.py fish-businessman
```

The tool prints the commands for one test picture. How these films work is in the [avatar film guide](../../AVATAR-FILMS.md).

- Code: [`film/`](film/). The shots are the functions at the end of [`film.py`](film/film.py)
- Storyboard, from the finished film: [storyboard.jpg](storyboard.jpg)
- Voices ([Kokoro](../../VOICES.md#voices-made-with-kokoro)): Mr. Finley `am_onyx`, the boss `bf_emma`, Dave `am_liam`
- Voice recordings: [`vo/`](vo/), one file per line, with words and lengths in [`lines.json`](vo/lines.json)
- Look tests and reference pictures: [`stills/`](stills/)

The whole film, from `workspace/fish-businessman`:

```
bash go.sh              # runs until every picture is there
v/bin/python audio.py
ffmpeg -framerate 24 -i fr/%05d.jpg -i mix.wav -pix_fmt yuv420p -crf 18 -c:a aac -b:a 192k -shortest film.mp4
```

## Script

*An office. MR. FINLEY, a businessman with a red fish's head, sits at his desk. His BOSS stands beside him. DAVE works at the next desk.*

**BOSS:** Mister Finley. This contract has to be signed by five.

**FINLEY:** Consider it signed.

*He puts pen to paper. It snaps and splatters ink.*

**FINLEY:** That was my good pen.

*A second pen snaps. A third pen snaps.*

**FINLEY:** These are all defective.

*He searches the potted plant.*

**FINLEY:** There you are.

*That one is no good either. He reaches into Dave's sandwich.*

**DAVE:** That's my lunch.

*He pulls out a pen.*

**FINLEY:** That's a pen.

*Snap.*

**FINLEY:** That was a pen.

*Finley lies with his head inside the water cooler. Dave waits with a paper cup.*

**FINLEY (underwater):** Found one.

*He stands on a box on his desk, his top half in the ceiling.*

**FINLEY (in the ceiling):** There's one up here!

*Snap.*

**FINLEY (in the ceiling):** Never mind.

*The clock reaches five. His desk is covered in broken pens.*

**BOSS:** Mister Finley. It's five o'clock.

**FINLEY:** I just need one more pen.

*A golden pen comes down from above on a line.*

**BOSS:** I would not touch that.

**FINLEY:** It's a very nice pen.

*He signs. The ink flows.*

**FINLEY:** It works.

*The line yanks him up through the ceiling. Papers flutter down. The boss holds up the contract.*

**BOSS:** Well. He signed it.

*Finley looks down through the hole.*

**FINLEY:** It still works!

*He drops back into his chair, holding the pen.*

**FINLEY:** Does anyone have a pen?
