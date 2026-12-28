# How the avatar films work

Sixteen of the films, among them every Mr. Finley, Dry Eye Eel and Tracksuit Crab story, were made with a different set of tools than the 38 films that [AGENTS.md](AGENTS.md) describes. This page is the guide to that set. The [film list](films/README.md#avatar-films) has them all.

| | Avatar films | The other 38 |
|---|---|---|
| Bodies and clothes | [vrm-avatar-maker](https://github.com/ffunch/vrm-avatar-maker), downloaded by the setup tool | `kit/human`, `kit/mpfb` in this repository |
| Movement | Written in code, with reaching hands (inverse kinematics) | Motion capture, `actor.py` |
| Speech | [Kokoro](https://pypi.org/project/kokoro-onnx/), free, on your own computer | Old recordings: ElevenLabs. [New lines](VOICES.md#record-a-new-line): Kokoro |
| Effects and music | All played by code in `audio.py`, no sound files | Sound files, and music by code in `mix.py` |
| Fire, smoke, colour | Painted over the rendered pictures by `fx.py` | In the 3D scene |
| Setup tool | `setup_avatar_film.py` | `setup_film.py` |

Because nothing here comes from a paid service, you can rebuild these films completely, voices included.

## Set up

You need Linux or WSL, [ffmpeg](https://ffmpeg.org), the Liberation and DejaVu fonts, Python 3.13 and about 1 GB of disk space.

```
python3.13 -m venv venv
venv/bin/pip install -r models/tools/requirements-avatar.txt

venv/bin/python models/tools/setup_avatar_film.py eel-cave
```

The first run downloads about 500 MB, once for all films. Then the tool copies the code to `workspace/eel-cave`, records the voices and prints the commands for a test picture. `--list` names the films.

In the code, `~/w` stands for the workspace. The setup tool fills in the real path, so run the code from a workspace and not from `films/`.

## How a film is made

1. **Script**, about 60 to 75 seconds, with every line. Each film's README has one.
2. **Voices.** `voices.py` records each line and saves its length and its sounds (phonemes) in `tts/lines.json`. Do this first, because the lines decide how long the shots are.
3. **Shots.** In `film.py` each shot is a function of the time in the shot, and one list has the names and lengths. At 24 pictures a second.
4. **Test pictures.** `film.py test ... shot@seconds` renders single moments, small. Look at one to three per shot and fix them before the long render. For every line, look once in the middle of a word: the speaker's mouth must be open, or the time in the shot does not match `OFF` in `audio.py`.
5. **Render.** Every script skips pictures that exist, so you can stop and start again. To redo a shot, delete its pictures.
6. **Fire, smoke and colour.** Films with `fx.py` render to `ex/*.exr`, and `fx.py` writes the finished pictures to `fr/`. Run every shot through it, also those without fire, or the colours will not match.
7. **Sound.** `audio.py` places the lines, effects and music and writes `mix.wav`.
8. **Join.** `edit.sh` adds the title and the sound.

## Files in a film folder

| File | Job |
|---|---|
| `film.py` (`cv.py` in eel-cave) | The shots, the camera and the list of lengths |
| `voices.py` | All lines: speaker, voice, speed, pitch |
| `audio.py` | Effects, music and the mix |
| `human.py` | Builds a person from the downloaded bodies, with skeleton, hair, clothes and face |
| `cast.py` | `Actor`, a person who stands, walks, reaches and holds things, and the people of the film |
| `lip.py` | Lip sync: `talk('line', t)` gives the mouth shape, from the sounds of the line and how loud it is |
| `fish.py`, `eel.py`, `crab.py`, `jester.py`, `llama.py`, `goose.py` | The characters who are not people |
| `gummy.py`, `props.py`, `burn.py` | Gummy bears, props, cigarettes and fire |
| `sets.py`, `office.py`, `street.py`, `cave.py` and others | Places |
| `render.py`, `batch.py`, `b.sh`, `go.sh` | Render settings, and the long render in several processes |
| `fx.py`, `fxall.py` | Fire, smoke, sparks and colour |
| `sheet.py`, `strip.py`, `T.sh`, `look.py` | Contact sheets and quick looks |

Every module with its functions is in [AVATAR-CODE-INDEX.md](AVATAR-CODE-INDEX.md). Who and what is in which film is in [CHARACTERS.md](CHARACTERS.md) and [SETS-AND-PROPS.md](SETS-AND-PROPS.md).

## Start a new film

1. Pick the film closest to yours. `burger-crash` for Mr. Finley, the eel and fire. `goose-toothpaste` for the crabs, without people. `force-of-habit` for a street with many people and much going on. `eel-cave` is the newest.
2. `setup_avatar_film.py THAT-FILM --to SOMEWHERE/new-film`.
3. Write your lines in `voices.py` and record them. Rewrite the shots in `film.py`. In `audio.py`, `OFF` says in which shot and at which second a line starts.
4. For another character, copy the module from the film in the index, with what it imports.

Metres and seconds, Z is up, the floor is at z=0, and everybody faces -Y when `yaw` is 0.

## The look

Realistic, not cartoon. Low warm sun, muted colours with one bold colour, a shallow depth of field, slow camera moves as in live action. Everybody is deadpan. Hold the pause after the joke.

## Sound that works on a phone

Most people hear these films on a phone, which plays almost nothing below 400 Hz. The voices must be clear above everything else, and the whole film must be loud and even. The mix at the end of [`force-of-habit/film/audio.py`](films/force-of-habit/film/audio.py) does this:

1. **Voices.** Cut the rumble below 90 Hz, lift the consonants between 2 and 5.2 kHz, even out loud and quiet words, and bring every line to one level.
2. **Under a line** turn effects and music down by about 86 percent and the background by half. Fade in and out, so it is not heard.
3. **The whole mix** goes through a gentle 2:1 compressor and a limiter that looks ahead.
4. **Loudness.** Measure with ffmpeg's `ebur128`, change the gain and measure again until it is -14 LUFS, give or take 0.15.
5. **Check.** The script prints for each line how many decibels the voice is above the rest, between 400 and 5000 Hz. If a line is low, turn the effect under it down, not the voice up.

The older films were mixed before this recipe, and are up to 2 decibels quieter or louder than -14 LUFS. Use the recipe for anything new.

## Lessons that cost time

**Speed**, on 4 processor cores without a graphics card
- A 1280x720 picture takes about 6 seconds, so a 70-second film takes about 3 hours. If a set is slower than that, simplify it before the long render.
- 2 to 4 samples with the denoiser are enough. One diffuse bounce, three bounces in all, and no glass or skin glow where nobody sees it.
- `NOTEX=1` skips painting the textures. Leave it out on the first run, which paints them into `tex/`.
- Try one process with 4 threads against four with one thread. In heavy sets the first was faster, 5 seconds against 7.5, and it needs less memory.

**Pictures in between.** For calm shots you can render every second picture and make the others by optical flow (`between()` in [`final-form/film/group1/fx.py`](films/final-form/film/group1/fx.py)). Do it before fire and colour. Do not use it for running, falling, pouring, fast hands, or things that pass close to the camera. The made pictures are a little softer, which can make the film shimmer: check with `shimmer.py` and even it out with `steady.py`, both in `final-form/film/`.

**Fire.** Anything that passes in front of Mr. Finley's fire needs its own `pass_index`, or the flames are painted over it.

**Keep in mind.** Nobody under age smokes, and Mr. Finley says no when a child asks.

**A long film** is easier in parts. [Final Form](films/final-form/README.md) shows how: shared sets and characters, one owner for each scene, silent clips with a list of line times, and one program that adds voices and music at the end.

## What was checked, and what is missing

From these files, one test picture of each film and of each part of the episode was rendered, and the sound of each short film was built. No film was rendered again from start to end, and the episode was not joined again. A few small steps were not kept, and the film's README says so where that matters. The storyboards are pictures from the finished films.
