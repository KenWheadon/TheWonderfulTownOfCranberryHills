# Notes from the build

Built on the code of Say It Out Loud, with Doreen's Diner from Lunch Ends at Two. New here: `void.py`, `extras.py`, and a new `place.py`. The old one is `place_k.py`.

- **What nobody says.** Vice Principal Void wants the last slice for itself. That is the joke, so every rule it finds is about whoever is in front of it. The creator asked for it after the first cut, where people were sent away for no reason. No line explains it. It looks at the pie, smells it, pulls the stand closer, holds its hands round it, and then it has a napkin and its own fork. Each time it is caught it stands up straight, and the music box stops.
- **What three centuries do has to fit the person.** In the first cut Mr. Noon came back and had named the chair, which was only odd. Now he is a clock with no time left. The loudest chips in town make no sound. Pastrami and nutmeg come out moldy and in lumps.
- **The goat stands in the line from shot 2 on.** He is not tall, so it is easy to miss him.
- **Order.** `voices.py KOKORO`, `mix.py ../out/mix.wav`, `film.py draft --shot S01` for every shot, `join.py out/time-out.mp4` from the folder above. `hearlines.py` listens to the voices, `hearlines.py ../out/mix.wav` to the finished sound.
- **Only the pictures in the cut are drawn.** A shot in `shots.py` is a little longer than what is used of it. `cut=` says which seconds, `FILM` is the shot list after the cut, and the sound, the storyboard and the film all go by `FILM`. `was=` names the shot of the first cut whose pictures are used again; to render everything new, ignore it.
- **Vice Principal Void is a hole in the picture, not a dark body.** `void.Void` computes a new body for every picture (`R.TICK`), and its material is a sky of stars fixed to the screen, so the stars stand still while it moves. Only the glasses, the collar, the cuffs and the eyes are ordinary things. After a holiday the sky is a sunset.
- **The hollow look is one number.** `void.hollow` mixes every material of a person towards grey and turns the eyes black. The value has keys, so it can wear off.
- **Walking off.** `walk()` in `shots.py` moves somebody the way they face and gives the feet to `dance`, so they do not slide. Give `who()` a `yaw` that points where they should go.
- `prim('cone')` does not exist in `people.prim`. It gives back the last thing that was made, and no error.
