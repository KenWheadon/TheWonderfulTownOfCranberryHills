# I Saw That (Eye Witness at Tony's Pizza): how to render it again
Built on the Fresh Pasta code. `setup_film.py i-saw-that` puts everything in place.
- `film/shots.py`: the shot list (24 shots, 1:20). Change one shot, delete its folder in `out/draft/`, render again.
- `film/pizza.py`: Tony's Pizza (`shop()`: the counter, the oven, the menu board, the open back door and its mud puddle, the front window with TONY'S PIZZA on the glass), the cook (`cook()`, a new man with a paper hat and a mustache), the dough (`dough(kind)`: plain, spit, mud, trash), the steel trash can with a hinged lid, the raccoon from `assets/animals`, the pizza box for the title card (`title()`).
- `pizza.extras` reads these keys in a shot: `dough=[dict(kind, at, spin, hold=(who,hand,t0,t1), fly=(t0,secs,to,height,turns), show)]`, `lid` (radians open, or a curve), `tip=(t0,secs)` (the can tipped out over the counter), `heap=t` (the can's contents land on the counter), `coon=dict(at,yaw,z,up,rock,nod,show,size)`, `spit=dict(who,t,to)`, `splash=(t,point)`, `nocan=True`.
- `film/film.py`: the sets `pizza` and `box`, Eye Witness's gaze and pupil from `gaze` and `pupil` in a shot, and `cam['shake_at']` for a camera shake at those times.
- Roles: `e` Eye Witness, `c` the cook, `p` Pig Man.
- `film/board.sh S03 S19` stills; `film/story.py OUT.jpg` storyboard; `film/chunk.sh` renders whatever is missing; `film/mix.py out/mix.wav` sound; `film/join.sh` makes the mp4.
- Every person stands: the only clips are standing and walking. The 88_06 clip walks off, so the cook uses 77_02 like everyone else.
Motion data: mocap.cs.cmu.edu, NSF EIA-0196217.
