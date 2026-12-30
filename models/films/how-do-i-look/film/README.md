# How Do I Look?: how to render it again

Built on the Hold the Pastrami code, with Eye Witness from Second Opinion, the snail from Mood Lighting, and a shop made from nothing. `setup_film.py how-do-i-look` puts everything in place. The shell scripts expect a virtual environment called `venv` in the workspace.

- `shots.py`: the shot list. `c` is the Cyclops, `w` Eye Witness, `h` Madame Hem, `n` Nana, `k` Kaylee, `e` Nelson. `look` is what they have on. Things that happen once are functions above the list, called by `do`.
- `wear.py`: `cyc(look)` and `wit(look)` with tunic, clean, white, floral, work, zebra, neck, rain, and `rain2` for goggles pushed up. The turtlenecks have the shapes `bulge` (his) and `down` (Eye Witness looks out). `hem()`, `dummy()`, `stain()` and `smear()`.
- `shop.py`: `build(dim=)`, `register()`, `receipt(metres)`, `umbrella()` with the shape `open`, `Flood(at, t0)`, whose `height(x, y, t)` tells other things where to float.
- `mocap.py`: `WALK` has catwalk clips made straight, so somebody can walk a line. `cat` is the graceful one, `strut` the proud one.
- `film.py board` for stills, `film.py test --every 5` for a small quick look at the movement, `render_queue.sh draft 1 S01 S02 ...` for finished pictures. Start it four times on 4 cores with the same list: each shot is taken once, and pictures already there are kept. The whole film takes about two hours at 960x540 with 3 samples.
- `strip.py OUT.jpg 250 8 S05` a sheet of one shot; `check.py` missing, black or jumping pictures; `story.py OUT.jpg` storyboard.
- `cutvo.py vo/master/eye-witness-elevenlabs.mp3` cuts Eye Witness's nine lines out of one recording. Without a file it writes beeps with the same timing, so the lids can be animated before the voice is there.
- Sound: `mix.py out/mix.wav`, then `join.sh` adds the title, the subtitles and the end card and makes the mp4. The mix is at -14.2 LUFS.
- `hear.py out/mix.wav`: two speech recognisers listen to every line, alone, in the mix, and as a phone in a noisy room plays it. All twelve lines came back right every time. Nobody has checked the music and effects by ear yet.

What took a second try:

- Somebody who walks towards the camera walks out of the picture. The Cyclops covers about 1.7 m a second in `cat`, so the camera has to back away.
- A light placed at the start of a walk leaves him dark at the end. `fillt` puts it where he will be.
- Water rising in the eye is a skin on the eyeball in `well()`, not a ball in front of it, which looked like a snout.
