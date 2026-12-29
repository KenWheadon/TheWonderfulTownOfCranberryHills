# Farty Boys, the promo: how to render it again
Built on the [Farty Boys](../../farty-boys/) code.
- `party.py`: the pink car, the tower with numbered floors, the night skyline and the roof. A shot has `ride=dict(at=, yaw=, path=)`, where `path(t)` gives height, nose up, lean and how far the springs are pressed. A person with `seat=(left, back, height, turn)` stands in the car and goes wherever it goes. `toots` are clouds from the exhaust, `dust` is a landing, `fill` are lights that travel along.
- `cam=dict(ride=1, ...)` makes the camera go up with the car. `shock=(second, metres)` shakes it at a landing.
- `shots.py`: the shot list, 5 shots, 240 pictures. `sup` are the words on the picture, drawn by `supers.py`.
- `lines.py`: the lines. `voices.py KOKORO_FOLDER` records them, `mix.py out/mix.wav` plays the band and mixes.
- `look.sh S01:.2,.9 S04:1.2` test stills on one sheet (`MODE=draft RES=320x180` for quick movement strips); `chunk.sh` renders what is missing; `join.sh` puts the words on and makes the mp4; `story.py OUT.jpg` the storyboard.
Motion data: mocap.cs.cmu.edu, NSF EIA-0196217.
