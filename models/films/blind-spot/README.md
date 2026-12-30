# Blind Spot

Dry Eye Eel can't find a gummy bear anywhere. There is one the size of a toddler stuck to his back. It has been there since [his first film](../dry-eye-eel/), so he walks into an eye doctor's, by accident, and has his eyes looked at.

Not on the playlist yet. This is the first draft. Watch it here: [blind-spot.mp4](blind-spot.mp4), 1:58, 854x480.

## Set it up

```
python models/tools/setup_avatar_film.py blind-spot
```

The tool prints the commands for one test picture. How these films work is in the [avatar film guide](../../AVATAR-FILMS.md).

- Code: [`film/`](film/). The set-up is in [`film.py`](film/film.py), the 32 shots in [`shots.py`](film/shots.py)
- Script: [SCRIPT.md](SCRIPT.md)
- Storyboard, from the finished film: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line, with words and lengths in [`lines.json`](vo/lines.json)
- The eye clinic, the carpet that unrolls, the beans and the eye drops: [`clinic.py`](film/clinic.py)
- Bean Can Woman, Spaghetti Hands and the gnome come from [Final Form](../final-form/), in [`cast2.py`](film/cast2.py). Spaghetti Hands wears glasses and a head mirror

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
| Dry Eye Eel | `e1` to `e21` | `bm_lewis`, a little lower |
| Bean Can Woman, at the front desk | `k1` to `k7` | `af_heart` |
| Spaghetti Hands, the eye doctor | `d1` to `d9` | `am_michael` |

The gnome does not speak. `audio.py` makes every sound and all the music.

## What to know before you change it

- He has no eyes from `work` on, so everything after that is told by voice, by smell, or by the eye on the floor. The six shots through that eye (`shoes`, `eat`, `pov1` to `pov4`) have a round edge, which `edit.py` paints on.
- The bear is in shot `rev`, the second one, so everybody knows from the start. Only he doesn't.
- The gnome follows the bear all the way: street, front desk, behind the door, the chase. In the last shot it has the ear.
- Run a new texture once with `TEXW=0 ./T.sh 640 3 walk@1`. Two processes that write textures at the same time break them, so `go.sh` and `T.sh` only read them.
