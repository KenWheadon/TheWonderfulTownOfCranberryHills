# Duck Machine: how to remake it
Needs `human/`, `mpfb/` and `library/` (as `lib`) from film-kit linked inside `film/`, `animals/duck.npz` and `mocap/77_02.pkl` (both in this tar), Python 3.13 with `bpy==5.3.1 numpy pillow scipy`, and ffmpeg. Everything expects to sit in `~/w/` (film/, vo/, sfx/, mocap/, venv/).
- `film/shots.py`: the shot list. Change a shot there, move its pictures out of `out/draft/Sxx/`, and render again.
- `run.sh JOBS SECONDS S01 S02 ...`: renders missing draft pictures. Three jobs at once is right for 4 cores and 15 GB.
- `film/mix.py out/mix.wav`: the soundtrack. `film/join.sh`: checks pictures, adds the title, makes the movie.
- `film/story.py OUT`: the storyboard. `anim.sh SHOT t1,t2`: quick movement stills.
- `film/gary.py` Gary, `film/ducks.py` ducks and Denise, `film/resto.py` restaurant and waiter.
Credits: duck by maxliebscher, animaJS (MIT); motion from mocap.cs.cmu.edu, NSF EIA-0196217; voices and effects ElevenLabs; Blue Danube by Strauss (public domain), played by mix.py.
