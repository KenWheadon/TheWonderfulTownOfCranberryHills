# Notes from the build

Built on The Shrimp Dance code, with Doreen's Diner from Lunch Ends at Two, the blind Cyclops and his pastrami, and the goat from Hold the Pastrami. New here: `place.py` (the stage, the karaoke machine, the foil curtain), `acting.py`, `singer.py`, `master.py`.

- **Order.** `song.py KOKORO g` (one singer at a time, several at once), `voices.py KOKORO`, `mix.py ../out/mix.wav`, `film.py draft --shot S01` for every shot, `join.py ../out/say-it-out-loud.mp4`. `songcheck.py` listens to the singers, `hearmix.py` to the finished sound.
- **`film.py` is general now.** It knows nothing about this story. A shot in `shots.py` says who is there, how they stand, what they hold and what flies, and `place.py` says who the letters are and what the room is. Please Hold uses the same file.
- **Whole phrases, not syllables.** `singer.phrase` lets Kokoro say the phrase in one breath and bends that to the tune, with the vowels stretched to the beat. Singing one syllable at a time was not understood. Said too slowly, Pig Man's "Say it" was heard as another word: `speed` and `sib` in `song.py` fix that.
- **Nobody hears the mime, the Cyclops or the goat's quiet verse.** Their recordings only move lips, and `mix.py` sets them to 0. Keep it that way.
- **The goat can sing.** `acting.singer_mouth` takes away the curtain that `bar.jaw` leaves between the lips and puts in a dark mouth, a tongue and the bottom teeth, which are the only front teeth a goat has.
- **From beat 100 to 105 there is nothing at all.** `quiet=` in `mix.py`. The band, the room and the noises stop, or the joke is only a quiet part.
- **The words on the screen light up when they should be sung**, also when nobody can hear them. That is how the audience knows what the mime is singing.
- Doreen's apron went into her when she stood away from the counter. `place.doreen` hangs it in front.
- `ONB` in `acting.py` takes beats, `KH` takes seconds. `beats.py` also has a HEART, which is a line of the song, so import `acting` last.
