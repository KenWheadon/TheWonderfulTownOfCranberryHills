# Notes from the build

Built on the Farty Boys code, with the bus stop, the poster and the boombox new in `place.py`, Mr. Noon and Doreen from Lunch Ends at Two, the snail from Mood Lighting, Eye Witness and the pastrami from How Do I Look?.

- **Order.** `song.py KOKORO` (or one singer at a time, `song.py KOKORO c`, several at once, then `merge.py`), `voices.py KOKORO n1 n2 d_thanks`, `cutvo.py ../vo/master/shrimp-detective.mp3`, `mix.py ../out/mix.wav`, `render_queue.sh S01 S02 ...`, `join.sh`. `hear.py ../out/mix.wav` listens to the finished sound.
- **The song leads.** `beats.py` has one clock for the feet, the cuts, the boombox lights and the singers. Beat 0 is the start of S04.
- **The words must be easy to hear.** One speech recogniser heard "trim dance". Three things fixed it: a louder "sh" when a syllable is sung, a little noise under each "sh" in the mix, and the band stepping back for that moment.
- **The poster has to be up in every shot before S21.** `poster=1` on the shot does it. Without it the sign shows, and the joke is gone. It happened in S18 and S19 on the first board.
- **Shrimp Detective's tail is hidden when he faces the camera.** In a wide stance its tip shows under the coat and looks like something else.
- **His coat follows his legs all the way now** (`shrimp.coat`), or his knees come through it in the low steps.
- **Extra little legs for Pig Man:** `extra=second` on him. Left off in S26, where he is seen from behind.
- **Whoever is shot stops singing.** `OUT` in `mix.py`, in beats.
- `voices.py` also made the stand-ins for Shrimp Detective in the rough cut.
- **When he sits, the coat lies flat on his legs:** `sit=` on him, 0 to 1. Without it you look into the coat like a pipe.
- **Hands in "Little legs" stay at the chest.** Lower down they looked wrong on Doreen.
- A line of his that starts right after another one is cut at the quietest place between the two (`cutvo.py`), or the L of "Little" is lost.
