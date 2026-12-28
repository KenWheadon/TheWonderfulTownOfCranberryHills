# The Bowl: film code
Needs, linked or copied inside this folder as in the earlier films: film-kit's `human/`, `mpfb/`, `library/`, Poly Haven downloads, animaJS, polyanimal and Mirada's seal.js (see the sushi kit README). Voices and effects are in `vo/` and `sfx/` of this tar; put them in `~/w/vo/<id>.mp3`, effects in `~/w/sfx/`. Python: bpy 5.3.1.
- `units.py`: every character on a ride. `Clown`, `Pig` (tandem, extra legs), `Snake` (manhole man), `Chef` (Sushi Man), `Gamer`, `Uni`, `Rig`/`Fed` (FBI), `beast`. Each takes path(t) -> world matrix.
- `crew.py`: FBI agents 1 to 6 and fans. `cast.py`, `folk.py`, `people.py`, `rider.py`: the merged character code underneath.
- `bowl.py` arena, `veh.py` vehicles, `chips.py` flying chips and chip sea, `crowd.py` bakes the crowd (`crowd0-2.blend`, not included; run it once).
- `shots.py` shot list, `film.py board|draft|final --shot S01`, `chunk.sh SECONDS SHOTS...`, `mix.py` sound, `join.sh` movie, `sheet.py` storyboard. `t_unit.py` renders one unit alone.
