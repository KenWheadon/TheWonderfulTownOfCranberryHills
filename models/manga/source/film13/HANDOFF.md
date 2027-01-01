# Chapter 13, SMOKING GUN (Volume 3, chapter 1): hand-off

**State:** redrawn on January 1, 2027 to round 3 of [Ken's notes](../../book-3/REVIEW-NOTES.md): [the rough PDF](../../smoking-gun-chapter-13-rough.pdf). Finished at 300 dpi on January 1, 2027: the pages are in [`pages/smoking-gun`](../../pages/smoking-gun), the inked panels in [`print-art/chapter-13`](../../print-art/chapter-13).

The idea in the creator's words is in [VOLUME-3.md](../../VOLUME-3.md). What was added to it is at the top of [SCRIPT.md](SCRIPT.md).

## Files

- `town.py`: the street with its shops, the office with its open door, empty parking spaces and meters, flames, bullets, the cigarette, the bottle of eye drops (`bottle()`, after `clinic.Bottle` of the film Blind Spot), and everybody who is not Shrimp Detective.
- `scenes.py`: what stands where. `panels.py`: pages, panels, cameras. `letters.py`: every word and sound. `review.py`: the light PDF.
- `avatars/`: Mr. Finley with his go-kart and Dry Eye Eel come from avatar films with another body system. `bake_fin.py` and `bake_eel.py` pose them in their own film's workspace and save plain meshes, one set for each pose, which `town.guest()` loads. The two `.blend` files (31 MB) are not in the repository; the scripts make them again in a minute.
- `crab.py` is the film Gummy Hoard's, unchanged. `park.py` and `nest.py` are chapter 11's. Manhole Man, the manhole and the grate are still in `town.py`, but no longer in the chapter.
- Ink rules: the `BOOK=='13'` lines in `../film/ink.py`. Solid red is the fire, the eel's tracksuit and Shrimp Detective. Mr. Finley's head is red dots with a white belly, his own dark business suit is black with a white shirt and a striped tie, and his kart is grey. A flying bullet is black (`PkSlug`) and the cigarette white, so that nobody mixes them up.

## Build it

1. `python models/tools/setup_film.py root-cause --to ~/w`, copy `~/w/film` to `~/w/film13`, and link the shared scripts from `../film/` and then this folder's files into it. Copy `source/fonts` to `~/w/fonts`.
2. Set up `in-my-way` and `burger-crash` with `setup_avatar_film.py --to ~/av/...`, and run the two bake scripts from there with `~/w/av13` as the target and `avatars/` on `PYTHONPATH`.
3. Roughs: `SC=.4 W=4 N=1 bash film13/render.sh 7a 7b`, then `SC=.4 python film13/page.py`, then `PYTHONPATH=film13 python film13/review.py OUT.pdf SCRIPT.md`.

## Good to know

- Flames are flat and turn to the camera, so they are made after the camera is set (`fire()` in `panels.py`).
- **Directions:** Shrimp Detective is on the left. Mr. Finley always drives off to the left and comes back from the right, so that he goes round the block the same way. Bullets fly to the right.
- The open revolver on pages 10, 24 and 30 is `opengun(n)`: `../film/revolver.py` with n rounds in seven chambers, seen by `overgun()`, a camera in the gun's own space. The cylinder swings out to his right and stays on its arm; the sheet is [revolver-reference.png](../../book-3/revolver-reference.png). Show it open only where he counts.
- **A red line stops at what it hits:** `flash(to='cig',stop=1)` in `letters.py`. `fan=` draws one line for each shot.
- The hand in the pocket on pages 26 and 27 is modelled for the close-up (`pockethand()`), and his arm is stretched to reach over his eye on page 29 (`longarm()`).
- Sizes that are made for the picture: Mr. Finley and his kart are 2.1 times as big behind the crabs on page 17, and the small heaps are bigger and closer to dad on page 31 (`heap4()`). On page 29 his feelers lie down, so that nothing crosses the drop (`dropin()`).
- Page 27 has its own layout, `under()`: a strip on top and two upright panels below it, because the eel is tall.
- The office has no shadows from its walls and ceiling (`visible_shadow`), or his white coat goes black in there.
- The sign over the office door says BASS, PIKE & ROE, as in the films (`office()` in `town.py`; Ken, December 31, 2026). Chapter 15 uses the same house.
- `lean=(forward, turn)`, in degrees.
- He fires seven times: two cigarettes, four crabs, one eel. The cylinder shows seven rounds on page 10, one on page 24 and none on page 30. Keep the count if a shot is added or cut.
- Page numbers start at 5 (`FIRST['13']` in `trim.py`) and the plan is `../../book-3/build/plan.py`.
- **The crab family walks in from the right** behind the whole first half: `walkers(x0)`, dad's place on the pavement, gets smaller from page 6 (36) to page 15 (3.6). Their order is dad, little one, mom, other little one (`WHO`).
