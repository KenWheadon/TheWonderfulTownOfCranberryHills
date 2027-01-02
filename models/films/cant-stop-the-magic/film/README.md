# Notes from the build

Built on the code of Time Out. Taco Shoes Guy comes from Shell Company, Fat Rat and his lovely book from Mood Lighting. New here: `place.py`, `skate.py`, `rats.py`, `props_.py`.

- **Order.** `voices.py KOKORO`, `mix.py ../out/mix.wav`, `film.py draft --shot S01 --res 1280x720 --spp 5` for every shot, `join.py out/cant-stop-the-magic.mp4` from the folder above. `hearlines.py` listens to the voices, `hearlines.py ../out/mix.wav` to the finished sound.
- **`voices.py` cuts his lines out of one recording.** `CUT` holds the seconds. Nothing has to be recorded again to change a line.
- **The half-pipe is a function.** `place.prof(s)` gives the place and the slope `s` metres along the curve, `place.H(x)` how high the ramp is at `x`. Skaters, crumbs and rats all stand on it with these two, so nothing floats or sinks.
- **He flies with `fling`.** It moves and turns the whole person round the middle of the body. `skate.on(s)` stands him on the curve, `skate.fly(y, fn)` throws him. His stance is `skate.crouch`.
- **Food that falls is worked out, not simulated.** `skate.Rain` knows where every piece is at any second, so a shot can be drawn from any picture. Pieces land on the ramp and stay there. `skate.shed` lets them fall out of his shoes.
- **The rats are one small mesh in four poses**, moved as a crowd: `props_.wave` follows him up and down the ramp, half a second behind, `props_.comet` follows him into the sky.
- **Tacos first, feet later.** From S18 on the tacos are switched off and the bare feet on. Before that the feet are hidden, because they stick out of the shells.
- **The cloud** is 34 balls that are thick in the middle and nothing at the edge (`props_.dustmat`). It needs more transparent bounces than the other shots, so `film.py` gives them to S21 and S22.
- **The music is his.** It is loud when we are with him, and thin and far away when we are with the people who have to watch: `HIM` and `FAR` in `mix.py`. It runs down like a tape when he looks at his feet.
- **A line that sounds wrong when you read it aloud.** "Cow, sow, simple do" came back as "cow, so". See `voices.py` for how it was mended without another recording.
