# Blind Spot

Dry Eye Eel can't find a gummy bear anywhere. There is one the size of a toddler stuck to his back. It has been there since [his first film](../dry-eye-eel/), so he walks into an eye doctor's, by accident, and has his eyes looked at.

Ken approved this cut as is on Dec 30, 2026, and it needs no larger render. It is the third cut, after two rounds of his notes. It is not on the playlist yet. Watch it here: [blind-spot.mp4](blind-spot.mp4), 1:44, 854x480.

## Set it up

```
python models/tools/setup_avatar_film.py blind-spot
```

The tool prints the commands for one test picture. How these films work is in the [avatar film guide](../../AVATAR-FILMS.md).

- Code: [`film/`](film/). The set-up is in [`film.py`](film/film.py), the 29 shots in [`shots.py`](film/shots.py)
- Script: [SCRIPT.md](SCRIPT.md)
- Storyboard, from the finished film: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line, with words and lengths in [`lines.json`](vo/lines.json)
- The eye clinic, the carpet that unrolls, the beans and the eye drops: [`clinic.py`](film/clinic.py)
- Bean Can Woman and Spaghetti Hands come from [Final Form](../final-form/), in [`cast2.py`](film/cast2.py). Spaghetti Hands wears glasses and a head mirror

The whole film, from `workspace/blind-spot`:

```
./go.sh 854 3                # width and samples. Run it again to carry on: finished pictures are kept
v/bin/python audio.py        # mix.wav, from edit.json and the recorded lines
v/bin/python edit.py         # preview.mp4
```

It takes about an hour and a half on four processor cores. `go.sh` makes `edit.json`, which the sound and the last step need.

## Voices

All made with [Kokoro](../../VOICES.md#voices-made-with-kokoro), as in their other films.

| Character | Lines | Voice |
|---|---|---|
| Dry Eye Eel | `e1` to `e19` | `bm_lewis`, a little lower |
| Bean Can Woman, at the front desk | `k1` to `k5` | `af_heart` |
| Spaghetti Hands, the eye doctor | `d1` to `d9` | `am_michael` |

`audio.py` makes every sound and all the music.

## What to know before you change it

- He has no eyes from `work` on, so everything after that is told by voice, by smell, or by the eye on the floor. The five shots through that eye (`shoes`, `eat`, `pov1`, `pov2`, `pov3`) have a round edge, which `edit.py` paints on.
- The bear is in shot `rev`, the second one, so everybody knows from the start. Only he doesn't.
- The glass door turns over about a level axis at half its height. `door()` in `shots.py` turns it, and `on_door()` carries him with it. It lets him in in `flip` and out in `out`.
- Run a new texture once with `TEXW=0 ./T.sh 640 3 walk@1`. Two processes that write textures at the same time break them, so `go.sh` and `T.sh` only read them.

## What the notes changed

| First cut | Now | Why |
|---|---|---|
| He walks into the door, and in the next shot he is inside | The door turns over with him on it, and he slides in on his front. Then: "That's a walk-in." | The line needs its picture first |
| "There are no beans." twice, with a carpet each time | "There are no gummy bears.", once | It answers his question, and a cover-up is only fresh the first time |
| A gnome follows the bear through seven shots | No gnome | He did nothing for the story, and was confusing to look at |
| A carpet covers the eye, and he is back on the street | He runs out after himself, and the eye is still on the floor | The last joke is the end |

The second cut also had the doctor bend down and ask "Oh. Is that an eyeball?" It came out: nobody needs to notice the eye for the joke to work. `pov2` now runs straight into `pov3` as one look.
