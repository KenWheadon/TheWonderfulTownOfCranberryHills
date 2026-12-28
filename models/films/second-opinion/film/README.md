# Second Opinion (Shrimp Detective cures his spaghetti wife)
47 shots, 2:37, 768x432, 24 pictures a second. Needs the film-kit (`human/`, `mpfb/`), Poly Haven downloads and `bpy==5.3.1` (Python 3.13). Unpack so that `film/`, `vo/`, `sfx/` and `mocap/` sit in `~/w`.
- `film/shots.py`: the shot list (camera, moves, lines). Change one shot and render only it.
- `film/opinion.py`: Salandra, the bowl, the experts, the vendor, all new sets and props. `film/film.py`: builds a shot.
- `film/board.sh S07 S12`: stills. `film/t.sh S10:1.2,3`: chosen moments. `film/chunk.sh`: whole draft, safe to stop and restart. `film/check.py OUT.jpg ids`: finds broken pictures.
- `film/cutvo.py`: cuts voice lines by loudness. `film/mix.py out/mix.wav`: soundtrack. `film/join.sh`: final movie under 20 MB. `film/story.py OUT.jpg`: storyboard.
Credit: motion capture from mocap.cs.cmu.edu, funded by NSF EIA-0196217.
