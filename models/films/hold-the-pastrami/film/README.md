# Hold the Pastrami: how to render it again
Built on the Loose Change code, with the bar and the animals from Omakase. `setup_film.py hold-the-pastrami` puts everything in place. The shell scripts expect a virtual environment called `venv` in the workspace.
- `shots.py`: the shot list. `c` is the Cyclops, `u` Sushi Man, `g` the businessman. Change one shot, delete its folder in `out/draft/`, render again.
- `bar.py`: `room()`, `tray`, `pyramid` and `boat` of sushi, `salmon()` with the shapes `flap`, `wrap` and `droop`, `goat()`, `jaw()` which gives him a mouth that opens, `goat_car()`.
- `film.py`: `blast` in a shot is the pastrami, `stack` the pile on Sushi Man's hand, `salmon` a flying fish, `poof` the smoke, `gtalk` lets the goat speak.
- `board.sh "S01 S02"` stills; `final.sh "S01 S02"` the finished pictures at 960x540, three shots at a time (it keeps what is there); `strip.py OUT.jpg 250 8 S05` a sheet of one shot; `check.py` missing, black or jumping pictures; `story.py OUT.jpg` storyboard.
- 3 samples a picture look the same as 4 here and are almost twice as fast. The whole film takes about two hours on 4 cores.
- Sound: `mix.py out/mix.wav`, then `join.sh` adds the title, the subtitles and the end card and makes the mp4. The mix is at -15.7 LUFS, a little under the -14 the guide asks for.
- `clearer.py`: a little more P in "pastrami", and a breath before it in "More pastrami". Run it in the workspace folder.
- `hear.py out/mix.wav`: two speech recognisers listen to every line. All lines came back right except small slips on "pastrami" ("Morpastrami", "Bastrami"). None sounds rude. Nobody has checked the music and effects by ear yet.
- A fin or a tail that floats beside the fish shows only in the finished size. `salmon()` now sews loose fins on.
