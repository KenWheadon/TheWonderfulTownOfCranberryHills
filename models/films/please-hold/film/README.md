# Notes from the build

Built with the general `film.py` and `acting.py` of Say It Out Loud, Madame Hem's shop from How Do I Look?, the Snail, two officers from Noise Complaint and the burglar from Market Price. New here: `place.py` (the police station, the cell, the telephone and its cord, a shop with less and less in it, what the Snail carries).

- **Order.** `song.py KOKORO o` (one singer at a time, several at once), `voices.py KOKORO`, `mix.py ../out/mix.wav`, `film.py draft --shot S01` for every shot, `join.py ../out/please-hold.mp4`.
- **The shop empties one thing at a time.** `gone=` on a shot lists what is no longer there, `load=` on the Snail what he has on his back. Keep both lists growing, or something comes back.
- **Where the music is.** `ROOM` in `mix.py`: in the station it is in the room, in the shop it comes out of a telephone, and it gets into the shop as she gives in.
- **The telephone** is in her left hand and at her ear by `place.phone(holder='h')`. With `mic=True` it is a microphone. The cord stretches as far as it has to. `via=` lifts it over somebody.
- **The missing note.** At beat 64 everybody stops, for four beats. The burglar has the note.
- The WANTED poster has a photograph of the Snail: `mug.py` makes it once, into `t/mug.png`, the first time the poster is needed.
