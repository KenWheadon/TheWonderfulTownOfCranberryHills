# Rugnarok: film code
Needs `human/` and `mpfb/` from `film-kit/film-kit.tar` inside this folder, Poly Haven assets and the car in `~/w/dl`, voices in `~/w/vo`, effects in `~/w/sfx`, CMU motion files in `~/w/bvh`, and Python 3.13 with bpy 5.x in `/root/venv`.
- `shots.py` shot list, dialogue timing. `film.py draft --shot S10` renders one shot (skips frames on disk; delete them to redo).
- `look.sh S10:1.2,3 S11` quick test frames on one sheet. `chunk.sh 555 S01 S02` renders missing draft frames, 3 shots at once.
- `levi.py` rug Leviathan. `town.py` downtown. `fx.py` dust, rubble, flying rugs, diamond hands, sparkles.
- `mix.py` sound and music. `sheet.py` storyboard. `join.sh` movie in two passes, under 20 MB.
Credits owed: Car Concept by Khronos (CC BY 4.0); bird from animaJS/polyanimal (MIT); motion from mocap.cs.cmu.edu, funded by NSF EIA-0196217.
