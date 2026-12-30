# An Arm and a Leg: how to render it again

Pancake Man comes from Short Stack, Gold Suit Man from Business Is Good, Nelson from Loose Change, the garden from Lunch Run. The house and what happens to it are new. `setup_film.py an-arm-and-a-leg` puts everything in place. The shell script expects a virtual environment called `venv` in the workspace, or `PY=/path/to/python`.

- `shots.py`: the shot list, with the lines and their times.
- `mortgage_acts.py`: one function per shot, with the shot's name. It builds the scene and returns the camera. `pancake()`, `gold(lost=, lose=)` and `nelson()` put the three people in, `hands(L=, R=)` says where the hands go and when, `up(t)` is the way the house rises and `flip(t)` the way it turns.
- `mortgage.py`: `house()`, `ground('house' | 'dirt' | 'hole')`, `board()` and `card()` for the rate, `spatula()`, `table(level)` for Nelson's breakfast (0 plate, 1 syrup, 2 candle, 3 wine, 4 rose), `Water`, `Spray` and `Crown` for the splash, `kitchen(wet=)` for the inside. `KNOB` is where his hand goes.
- `film.py board` for stills, `film.py test --every 6 --res 480x270` for a quick look at the movement, `film.py draft --shot S01 --threads 1` for finished pictures. Start four shots at a time on 4 cores: a picture takes 4 to 6 seconds that way, and the whole film less than an hour. Pictures already on disk are kept.
- Sound: `mix.py out/mix.wav`, then `join.sh` adds the title and the end card and makes the mp4. The mix is at -13.8 LUFS.
- `cutvo.py REPO/models/films` cuts the two stars' lines out of their first films again, with the word timings.
- `hear.py out/mix.wav`: two speech recognisers listen to every line alone and in the mix. Every line came back right, except the two screams and the line that is cut off on purpose ("I have a..."). Nobody has checked the voices, music or effects by ear yet.
- `story.py OUT.jpg` storyboard, `check.py` missing, black or jumping pictures, `strip.py` a sheet of one shot.

What took a second try:

- The joke has to work with the sound off, so each saying happens to the house in one wide shot with nothing else moving: up, underwater, flipped.
- In S25 he looks for his mortgage. With his back to the camera nobody saw his face fall, so he turns his head first and the house slides up behind him.
- A thumbs up from an arm without a body reads only if the thumb stands clear of the fist against a plain background.
