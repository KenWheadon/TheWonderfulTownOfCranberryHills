# Return Window
Unpack to `~/w`. Inside `film/`, link `human`, `mpfb` and `lib` to film-kit's `human/`, `mpfb/`, `library/`. Clone una-dinosauria/cmu-mocap and set `CM` in `mocap.py`. Needs `bpy==5.3.1` in `~/w/venv` and ffmpeg.
- `shots.py`: shot list. `film.py draft --shot S08` renders one shot; it skips pictures already on disk, so move them away to redo one.
- `run.sh JOBS SECONDS shots...` renders several shots (keep to 3 jobs). `board.sh` + `story.py`: storyboard. `mix.py OUT.wav`: sound. `join.sh`: the movie.
- `nana.py` Nana, Todd, purse, slime. `haunt.py` the blender. `store.py` the store.
- Credit owed: motion from mocap.cs.cmu.edu, funded by NSF EIA-0196217.
