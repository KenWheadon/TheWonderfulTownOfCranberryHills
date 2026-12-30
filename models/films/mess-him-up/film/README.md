# Notes from the build

Built on the code of The Shrimp Dance: its street and the snail. Spaghetti Hands comes from Finger Food (`paws.py`), the frog boss from Business Meh (`frogs.py`, with new eyelids), the Gym Guy from Tandem (`folk.gymbro()`).

- **Order.** `cutvo.py`, `film.py board --shot S01`, `story.py ../t/story.jpg`, `mix.py ../out/mix.wav`, `hear.py ../out/mix.wav`, `render_queue.sh S01 S02 ...`, `join.sh`.
- **Seven hits.** The last line is "It was seven", so count them if you change anything: S06, S09, S11, S14, S17, S21, S27. The stains add up from shot to shot (`STAINS` and `had()` in `shots.py`), and after the second hit a noodle stays on his head.
- **The music only plays in the Gym Guy's head.** Whenever a shot belongs to the two gentlemen it is a quiet street with birds. Hit six and the shot in space have no sound at all.
- **Noodles that land on somebody.** `Paw(cols=[...])` takes the skin of another person (`fight.skin_points`) and the noodles lie on it and slide off. `touch=1` on a shot does it for the frog. He has to stand still: his skin is read once, at the start of the shot.
- **One noodle that does as it is told:** `fight.reach(goal, how much)`. The simulation is right for a slap and useless for one finger on the end of a nose.
- **The glow stands behind him.** Tongues of light in front of his face hid it, so only skin that faces away from the camera gets them.
- **Poses** are written in the person's own directions, left, forward, up, from the chest: `P_()` for a hand, `B_()` for the body, `between()` to go from one to the next.
- A sauce stain in tomato red looks like blood on a white suit. It is orange now.
- **The frog's eyelids are changed in this film's `frogs.py`.** In the older films a half closed lid shrinks into the eyeball, so a blink looks like the eye popping open. Here every pose is the open lid turned about the eye, with a `mid...` shape for half way that `film.py` drives. Copy both when a frog blinks in close-up.
- **Arms straight up need `elbow=1`** on that person in the shot (`actor.py`). The forearm then follows the upper arm; without it the elbow is wrung like a towel.
- The two stand 0.98 m apart. At 1.16 m the noodles missed him.
