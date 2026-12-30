# Notes from the build

Built on the code of Say It Out Loud, with Doreen's Diner from Lunch Ends at Two. New here: `void.py`, `extras.py`, and a new `place.py`. The old one is `place_k.py`.

- **Order.** `voices.py KOKORO`, `mix.py ../out/mix.wav`, `film.py draft --shot S01` for every shot, `join.py out/time-out.mp4` from the folder above. `hearlines.py` listens to the voices, `hearlines.py ../out/mix.wav` to the finished sound.
- **Only the pictures in the cut are drawn.** A shot in `shots.py` is a little longer than what is used of it. `CUT` says which seconds, `FILM` is the shot list after the cut, and the sound, the storyboard and the film all go by `FILM`.
- **Vice Principal Void is a hole in the picture, not a dark body.** `void.Void` computes a new body for every picture (`R.TICK`), and its material is a sky of stars fixed to the screen, so the stars stand still while it moves. Only the glasses, the collar, the cuffs and the eyes are ordinary things. After a holiday the sky is a sunset.
- **The hollow look is one number.** `void.hollow` mixes every material of a person towards grey and turns the eyes black. The value has keys, so it can wear off with a pop (S32).
- **The fall is quick and the clock is slow.** One second on the wall is 200 years in the corner. S09 to S11 all happen between two ticks.
- **Nobody acts against who they are.** The mime makes no sound before, during or after. Doreen never hurries and comes back the same. The Cyclops tries to be polite and gets as far as one slice of pastrami. The goat eats everything.
- **S20 has no sound at all after he starts to lean.** `quiet=` in `mix.py`.
- When the mime lies on his side, his legs have to be brought together (`LEGS` in `shots.py`), or the lower one goes through the floor.
- `prim('cone')` does not exist in `people.prim`. It gives back the last thing that was made, and no error.
