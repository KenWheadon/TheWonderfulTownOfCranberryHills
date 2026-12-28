# JOB SECURITY: code
Firefighters who set the fires they put out. 17 shots, 98 s plus end card, 24 pictures a second.
- `shots.py` the whole film: times, places, faces, aims (`fire`/`water` with `aim`, `up`, `kick`), jets, burning shops, burnt shops, camera
- `film.py board|draft|final --shot S01 --at 1.2` pictures; `look.sh S01:1.2` quick stills; `chunk.sh` the draft, three at once, can be restarted
- `blaze.py` fire, smoke, water and steam as cards facing the camera (one mesh per kind, refilled per picture), people on fire, soot, wet, burnt shop fronts; `flamesim.py` makes its picture sheets in `gen/`
- `crew.py` the three firefighters (helmets, tanks, nozzles, hoses, burning moustache), baker, ice shop owner; `town.py` Main Street, fire engine, cake, balloons
- `mix.py OUT.wav` sound and music, `cutvo.py` voice lines, `story.py` storyboard, `check.py` picture check, `join.sh` title, end card and movie
Needs from film-kit: `human/`, `mpfb/`, `library/` (as `lib`), Poly Haven downloads (`getph.py`), CMU mocap subjects 09 77 104, and in ~/w: `vo/`, `sfx/` (both in this archive).
