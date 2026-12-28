# The Nugget Who Knew Too Much
Script and shot list by the creator, plus the grabbed, dipped and eaten nuggets added later (version 2: shots 2, 3 and new S14, S15, S16). 16 shots, 99.8 s.
Version 3 is the tight cut: snap.py says which part of each shot is kept and how fast (70 s, 26 pictures a second, same rendered pictures); mix.py and join.sh follow it.
shots.py is the shot list. film.py builds and renders: `python film.py draft --shot S04 --threads 2`. look.sh makes quick stills, chunk.sh the whole draft (resumable), check.py finds missing or frozen pictures, mix.py the soundtrack (`python mix.py out/mix.wav`), join.sh the movie, story.py the storyboard.
New here: nug.py (nugget and french fry), gull.py, rest.py (fast food restaurant, lobby, car park), staff.py, extras.py (mop, loose fries).
Expects ~/w with film/, vo/, sfx/, dl/ (Poly Haven), animals/duck.npz, cmu/ (CMU motion capture), and human/, mpfb/, lib from the film-kit. Python 3.13 with bpy 5.3.1, numpy, pillow, scipy.
Lesson: draft uses light_sampling_threshold .05, 25% faster with the same look.
