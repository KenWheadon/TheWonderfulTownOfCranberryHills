# Noise Complaint (Detective Shrimp): how to render it again
Built on the Second Opinion code. Needs film-kit (`human/`, `mpfb/`), motion data and assets in the same places as the earlier Shrimp films; see their READMEs. `setup_film.py noise-complaint` puts all of it in place.
- `film/shots.py`: the shot list (50 shots, 2:40). Change one shot, delete its folder in `out/draft/`, render again.
- `film/noise.py`: the people, bongos, chips, baguette, form, notebook, cricket, loading the revolver, pocket contents, library, police car, `Band` (one-man band; `amp(t)` is how loud), `glow`.
- `film/board.sh S13 S19` stills; `film/t.sh S19:1,2.2` moments; `film/story.py OUT.jpg` storyboard; `film/look.py OUT.jpg S03` check a finished shot.
- `film/chunk.sh` renders whatever is missing (safe to stop and restart). `film/cutvo.py` cuts voices. `film/mix.py out/mix.wav` sound. `film/join.sh` makes the mp4 (< 20 MB).
- `film/gen/shirt_shhh_dye.jpg` is the noisy man's shirt, the kit's T-shirt with SHHH on it. `form.png` and `book.png` are drawn again by `noise.py` at each render, with the Inter font.
- `world=dict(clear=[14.9])` removes the street lamp or tree at that x when it blocks the view.
Motion data: mocap.cs.cmu.edu, NSF EIA-0196217.
