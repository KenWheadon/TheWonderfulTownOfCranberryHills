# FINGER FOOD (Shrimp Detective vs. Spaghetti Hands)
Unpack into ~/w (film/ vo/ sfx/ mocap/). Needs film-kit's human/ and mpfb/ linked into film/, the asset library at film/lib, and `bpy` 5.3.1 in ~/w/.venv.
- `shots.py` the 35 shots; `film.py draft --shot S05` renders one; `board.sh S05 S06` test stills; `chunk.sh` renders everything (stop and start freely)
- `paws.py` Spaghetti Hands: evening dress, simulated noodle hands (`Paw`), giant hands (`big_hand`), wrapping round someone (`wrap`)
- `concert.py` grand piano and stage, the sunny street, the sauce handprint; `noir.py` night street and title; `shrimp.py` Shrimp and the revolver; `spag.py` anything to spaghetti
- `vocut.py` cuts the two voice recordings; `mix.py out/mix.wav` the sound; `join.sh` the movie; `story.py OUT.jpg` the storyboard; `check.py OUT.jpg S01 S02` contact sheet
Motion capture data from mocap.cs.cmu.edu, created with funding from NSF EIA-0196217.
