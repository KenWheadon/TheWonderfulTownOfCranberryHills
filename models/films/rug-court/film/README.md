# Rug Court
- `shots.py`: shot list, acting, cameras. `film.py draft --shot S10` renders one shot (skips pictures on disk; delete to redo). `run.sh 3 540 S01 S02 ...` renders missing pictures.
- `moth.py` Dennis; `gown.py` judge, prosecutor, clown; `court.py` the courtroom, exhibits, doormat, jury, lamp.
- `mix.py out/mix.wav` soundtrack; `story.py` storyboard; `join.sh` checks counts, adds the title, encodes under 20 MB.
- Expects the code in `~/w/film`, voices in `~/w/vo`, effects in `~/w/sfx`, mocap clips in `~/w/mocap`, and `human/`, `mpfb/`, `lib` (the kit library) from the shared film kit linked inside `film/`. Python 3.13, bpy 5.3.1, numpy, pillow, scipy.
- Credit owed: motion from mocap.cs.cmu.edu, funded by NSF EIA-0196217. Voices and effects: ElevenLabs. Music is made in `mix.py`.
