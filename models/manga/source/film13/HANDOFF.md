# Chapter 13, SMOKING GUN (Volume 3, chapter 1): hand-off

**State:** redrawn on December 31, 2026 to [Ken's notes](../../book-3/REVIEW-NOTES.md): [the rough PDF](../../smoking-gun-chapter-13-rough.pdf). Do not start the 300 dpi render until Ken asks for it.

The idea in the creator's words is in [VOLUME-3.md](../../VOLUME-3.md). What was added to it is at the top of [SCRIPT.md](SCRIPT.md).

## Files

- `town.py`: the street with its shops, the office with its open door, empty parking spaces and meters, flames, bullets, the cigarette, the eye dropper, and everybody who is not Shrimp Detective.
- `scenes.py`: what stands where. `panels.py`: pages, panels, cameras. `letters.py`: every word and sound. `review.py`: the light PDF.
- `avatars/`: Mr. Finley with his go-kart and Dry Eye Eel come from avatar films with another body system. `bake_fin.py` and `bake_eel.py` pose them in their own film's workspace and save plain meshes, one set for each pose, which `town.guest()` loads. The two `.blend` files (31 MB) are not in the repository; the scripts make them again in a minute.
- `crab.py` is the film Gummy Hoard's, unchanged. `park.py` and `nest.py` are chapter 11's. Manhole Man, the manhole and the grate are still in `town.py`, but no longer in the chapter.
- Ink rules: the `BOOK=='13'` lines in `../film/ink.py`. Solid red is the fire, the eel's tracksuit and Shrimp Detective. Mr. Finley's head is red dots with a white belly, his suit is striped and his kart is grey.

## Build it

1. `python models/tools/setup_film.py root-cause --to ~/w`, copy `~/w/film` to `~/w/film13`, and link the shared scripts from `../film/` and then this folder's files into it. Copy `source/fonts` to `~/w/fonts`.
2. Set up `in-my-way` and `burger-crash` with `setup_avatar_film.py --to ~/av/...`, and run the two bake scripts from there with `~/w/av13` as the target and `avatars/` on `PYTHONPATH`.
3. Roughs: `SC=.4 W=4 N=1 bash film13/render.sh 7a 7b`, then `SC=.4 python film13/page.py`, then `PYTHONPATH=film13 python film13/review.py OUT.pdf SCRIPT.md`.

## Good to know

- Flames are flat and turn to the camera, so they are made after the camera is set (`fire()` in `panels.py`).
- **Directions:** Shrimp Detective is on the left. Mr. Finley always drives off to the left and comes back from the right, so that he goes round the block the same way. Bullets fly to the right.
- The inside of the revolver on pages 11, 27 and 34 is `opengun(n)`: n rounds in six chambers. His own body is hidden in those panels, or it covers the camera.
- The office has no shadows from its walls and ceiling (`visible_shadow`), or his white coat goes black in there.
- `lean=(forward, turn)`, in degrees.
- He fires seven times: two cigarettes, four crabs, then he loads **one last bullet** (page 27) for the eel, so that the gun is empty on page 34. Keep the count if a shot is added or cut.
- Page numbers start at 5 (`FIRST['13']` in `trim.py`) until Volume 3 has a page plan.
