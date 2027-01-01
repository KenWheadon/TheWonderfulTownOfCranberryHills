# Notes from the build

Built on the code of Time Out. New here: `records.py`, `effects.py`, `goatsong.py`, `storyboard.py`, and a new `place.py` (the shop).

- **The song came first, so everything is counted in its beats.** 13 pictures a beat. Beat 0 is the first beat of the band, the film starts at beat -6. `SH(b0, b1, ...)` in `shots.py` is a shot from one beat to another, so a cut is always on the music.
- **Lips.** `words.json` has the time of every syllable, and the mouths of Vice Principal Void, the records and the goat all go by it.
- **The sound is the song's own mix.** `python ../../../music/living-records/sing.py KOKORO` once, then `FILM=<this folder> python .../living-records/mix.py ../out/mix.wav`. Without `FILM` the same script makes the song alone.
- **Order.** `film.py board` and `storyboard.py OUT.jpg`, `film.py draft --shot S01` for every shot, the sound, `join.py out/living-records.mp4`.
- **What nobody says.** The customers lose the song while they stand there: a note is pulled out of the ear, and the person turns grey (`void.hollow`). The jars on the shelves are all the songs anybody ever heard here.
- **The gold record is the last song**, and the goat in the tie eats everything. That is how this song ends, too.
- **A record is one object that is computed for every picture** (`records.Rec`): face, mouth, arms, and `spent`, which takes the color out of it once it has been played.
- **Keep the horn off the goat.** The gramophone's horn hid his face in the first boards of shots 40, 42 and 43. The camera went up and the horn was bent to the other side.
