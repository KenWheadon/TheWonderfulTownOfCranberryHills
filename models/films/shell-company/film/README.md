# SHELL COMPANY
A guy in taco shoes, a bank that only does cheeseburgers, and a Moray Eel who is all in on burgers. `shots.py` is the shot list; `film.py draft --shot S08` renders one shot (it skips pictures already on disk; move them away to redo). `run.sh 3 3000 S01 S02 ...` renders several at once, `board.sh 4 S01 ...` makes storyboard stills.
`food.py` tacos, burgers, skateboard, flying debris, puffs; `eel.py` the Moray Eel and his briefcase; `troupe.py` the skater and the teller; `bank.py` the street, the bank hall and the live price ticker; `mix.py` the sound; `join.sh` the movie with its title; `story.py` the storyboard.
Needs film-kit's `human/`, `mpfb/` and `library/` (as `lib`) linked inside `film/`, the CMU motion clone (see the sushi master kit), Poly Haven downloads in `~/w/dl`, and voices and effects in `~/w/vo`, `~/w/sfx`. Python 3.13 with bpy 5.3.1, numpy, pillow, scipy, scikit-image.
Motion data from mocap.cs.cmu.edu, funded by NSF EIA-0196217.
