# Models and film code

Everything needed to rebuild, change and extend the Cranberry Hills films: characters, sets, props, voices, music, storyboards and the Blender code that renders them. Take it, change it, make new episodes.

![One picture from each film, rendered from this folder](preview.jpg)

## Start here

| You want | Go to |
|---|---|
| To make a film with an AI assistant, or you are one | [AGENTS.md](AGENTS.md) |
| The films with Mr. Finley, Dry Eye Eel and the Tracksuit Crab, which work differently | [AVATAR-FILMS.md](AVATAR-FILMS.md) |
| A character, and the code that builds it | [CHARACTERS.md](CHARACTERS.md) |
| A place, prop or effect | [SETS-AND-PROPS.md](SETS-AND-PROPS.md) |
| Every function, with its arguments | [CODE-INDEX.md](CODE-INDEX.md), for the avatar films [AVATAR-CODE-INDEX.md](AVATAR-CODE-INDEX.md) |
| One film: code, storyboard, shot list, recordings | [films/](films/README.md) |
| To record new lines, free, with Kokoro | [VOICES.md](VOICES.md#record-a-new-line) |
| The sound effects list | [SOUNDS.md](SOUNDS.md) |
| The Shrimp Detective manga, eight chapters | [manga/](manga/README.md) |
| What you may do with it, and whom to credit | [CREDITS.md](CREDITS.md) |

The stories themselves are in [`wiki/`](../wiki/README.md) and [`sources/scripts.md`](../sources/scripts.md).

## Render a first picture

You need Python 3.13, about 1 GB of disk space per film, and [ffmpeg](https://ffmpeg.org) for sound and video. No Blender install and no graphics card are needed: `bpy` is Blender as a Python package.

```
python3.13 -m venv venv
venv/bin/pip install bpy==5.3.1 numpy scipy pillow scikit-image imageio-ffmpeg

venv/bin/python models/tools/setup_film.py al-dente
cd workspace/al-dente/film
../../../venv/bin/python film.py board --shot S01
```

The picture lands in `workspace/al-dente/out/board/S01/`. `setup_film.py --list` names the other films. The 18 [avatar films](AVATAR-FILMS.md) have their own tool, `setup_avatar_film.py`. On Windows use `venv\Scripts\python`; the Python parts work there, the `.sh` helper scripts need WSL or Git Bash. The code was written and tested on Linux.

The helper scripts look for `venv` or `.venv` inside the film's workspace. Link or copy yours there before you use them.

## What is in the folders

- `kit/`: people (MakeHuman bodies, skins, hair, clothes, rig) and a small furniture library
- `films/`: one folder per film
- `assets/`: files that several films share, painted animals, a car
- `music/`: the Shrimp Detective theme, and [the Living Records song](music/living-records/), sung by Vice Principal Void, with [its video](films/living-records/). The other tunes are played by code in each film's `mix.py`
- `manga/`: finished chapters as PDF, and the code that inks them
- `tools/`: `setup_film.py` and `setup_avatar_film.py` build a working folder, `record_line.py` records a voice line, `code_index.py` rebuilds the code indexes
- `examples/`: one character in one picture, in 30 lines

The characters are made by code, so there are no `.blend` files. To get one, add `bpy.ops.wm.save_as_mainfile(filepath='x.blend')` after a scene is built, or export with `bpy.ops.export_scene.gltf`.

## What is missing, and why

- **Sound effect files.** ElevenLabs does not allow its sound effects to be passed on as separate files. The setup tool puts inaudible stand-ins in their place, so the mixers run. [SOUNDS.md](SOUNDS.md) lists what to make or replace.
- **Poly Haven models and textures, and the motion capture clips.** They are free and the setup tool downloads the ones a film needs.
- **The finished films.** They are on [YouTube](https://youtube.com/playlist?list=PLNmQumVO6xuE). [Noise Complaint](films/noise-complaint/), [Market Price](films/market-price/), [Lunch Ends at Two](films/lunch-ends-at-two/), [Mood Lighting](films/mood-lighting/), [Housewarming](films/housewarming/), [Hold the Pastrami](films/hold-the-pastrami/), [How Do I Look?](films/how-do-i-look/), [In-Flight Meal](films/in-flight-meal/), [The Shrimp Dance](films/shrimp-dance/), [Not Beans](films/not-beans/), [Living Records](films/living-records/), [An Arm and a Leg](films/an-arm-and-a-leg/), [Arm's Length](films/arms-length/), [Off the Table](films/off-the-table/), [Say It Out Loud](films/say-it-out-loud/), [Please Hold](films/please-hold/), [I Don't Know](films/i-dont-know/), [Time Out](films/time-out/), [Mess Him Up](films/mess-him-up/), [Lunch Run](films/lunch-run/), [Can't Stop the Magic](films/cant-stop-the-magic/), [Blind Spot](films/blind-spot/), [Dry Clean Only](films/dry-clean-only/), [Bear Trap](films/bear-trap/), [Farty Boys](films/farty-boys/), its [ten-second promo](films/farty-boys-promo/) and the [Tony's Pizza](films/tonys-pizza/), [Rug Exchange](films/rug-exchange/), [Dennis, Attorney at Law](films/dennis-attorney-at-law/), [Gary's Snacks](films/garys-snacks/), [Suds & Duds](films/suds-and-duds/), [First National Bank](films/first-national-bank/), [Melikoi](films/melikoi-also-a-detective/), [Doreen's Diner](films/doreens-diner/) and [Sole Mates Shoes](films/sole-mates-shoes/) commercials and the [Regular Guy](films/a-regular-guy/) ad are not published yet, so their videos are in their folders.
