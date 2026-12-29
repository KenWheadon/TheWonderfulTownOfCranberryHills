# Chapter 13, SMOKING GUN (Volume 3, chapter 1): hand-off

**State:** script and rough pages sent on December 29, 2026: [the rough PDF](../../smoking-gun-chapter-13-rough.pdf). Waiting for the creator's notes. Do not start the 300 dpi render until they ask for it.

The idea in the creator's words is in [VOLUME-3.md](../../VOLUME-3.md). What was added to it is at the top of [SCRIPT.md](SCRIPT.md).

## Files

- `town.py`: the street with its shops and signs, the manhole, the grate, the parking space, the mailbox, flames, bullets, the cigarette, the eye dropper, and everybody who is not Shrimp Detective.
- `scenes.py`: what stands where. `panels.py`: pages, panels, cameras. `letters.py`: every word and sound. `review.py`: the light PDF.
- `avatars/`: Mr. Finley with his go-kart and Dry Eye Eel come from avatar films with another body system. `bake_fin.py` and `bake_eel.py` pose them in their own film's workspace and save plain meshes, one set for each pose, which `town.guest()` loads. The two `.blend` files (31 MB) are not in the repository; the scripts make them again in a minute.
- `crab.py` is the film Gummy Hoard's, unchanged. `park.py` and `nest.py` are chapter 11's. Manhole Man is `oldcast.Snake`.
- Ink rules: the `BOOK=='13'` lines in `../film/ink.py`. Red is the fire, Mr. Finley's face, his kart, the eel's tracksuit and Shrimp Detective.

## Build it

1. `python models/tools/setup_film.py root-cause --to ~/w`, copy `~/w/film` to `~/w/film13`, and link the shared scripts from `../film/` and then this folder's files into it. Copy `source/fonts` to `~/w/fonts`. The run on pages 12 and 13 is the CMU clip `09_01.bvh`, in `~/w/cmu/data/009/`.
2. Set up `in-my-way` and `burger-crash` with `setup_avatar_film.py --to ~/av/...`, and run the two bake scripts from there with `~/w/av13` as the target and `avatars/` on `PYTHONPATH`.
3. Roughs: `SC=.4 W=4 N=1 bash film13/render.sh 7a 7b`, then `SC=.4 python film13/page.py`, then `PYTHONPATH=film13 python film13/review.py OUT.pdf SCRIPT.md`.

## Good to know

- Flames are flat and turn to the camera, so they are made after the camera is set (`fire()` in `panels.py`).
- The manhole is wider than a real one, and the kart on page 30 is a little smaller than elsewhere, so that it fits.
- `lean=(forward, turn)`, in degrees.
- He fires six bullets and says "Two left" on page 23. Keep the count if a shot is added or cut.
- Page numbers start at 5 (`FIRST['13']` in `trim.py`) until Volume 3 has a page plan.
