# Arm's Length: how to render it again

Built on the Business Meh code, with the Mega Mart from Return Window. `setup_film.py arms-length` puts everything in place. The shell scripts expect a virtual environment called `venv` in the workspace.

- `shots.py`: the shot list. `m` is Business Meh, `t` Todd, `b` the man with the coffee, `k` and `f` the rest of the queue. `NEAR` is everything after the counter has come to him. `cap` is a measuring line, drawn on by `join.sh`.
- `reach.py`: `grabber()` with the key `jaw` for how far it is open, `aim(from, to)` puts one between two points, `counter()` is one group that can float, `pocket()` is his breast pocket with the receipt in it, and `PROPS` lists what a shot can ask for by name.
- A shot's `float` moves the counter: a function of time that gives how far, how high and how tilted. Todd goes with it by his `path`.
- `todds_counter` puts the counter, the yellow line and Todd into Meh's office.
- `film.py board` for stills, `render_queue.sh draft 1 S01 S02 ...` for finished pictures. Start it four times on 4 cores with the same list: each shot is taken once, and pictures already there are kept. The whole film takes about three hours that way.
- `strip.py OUT.jpg 250 8 S05` a sheet of one shot; `check.py` missing, black or jumping pictures; `story.py OUT.jpg` storyboard.
- Sound: `mix.py out/mix.wav`, then `join.sh` adds the title, the measuring lines and the end card and makes the mp4.

What took a second try:

- A person who looks at the claw while the claw follows his pocket goes round in circles, because his pocket moves with his head. `POCK` gives a fixed place when it is asked in the middle of a pose.
- When Meh looks down at his pocket, his head hides it. He looks at the ceiling instead, like somebody at the dentist, which is also funnier.
- Todd held up a receipt with the blank side to the camera, because he was reading it. Now we get the printed side.
