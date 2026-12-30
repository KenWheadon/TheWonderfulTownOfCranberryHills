# Off the Table: how to render it again
`setup_film.py off-the-table` puts everything in place. The shell scripts expect a virtual environment called `venv` in the workspace, and a folder `log`.
- `shots.py`: the shot list. Change one shot, delete its folder under `out/`, render again. Business Meh sits at the left end of the table, Gold Suit Man at the right, and things are washed off the front edge, towards the camera.
- `film.py MODE --shot S01`: `board` is stills, `preview` 768x432 with 4 samples (about 6 seconds a picture on one core), `draft` 1280x720, `final` 1920x1080. Pictures on disk are kept.
- `render.sh preview 4 S01 S02`: several shots at once, one core each. `brd.sh 768x432 S01 S02`: storyboard pictures. `strips.sh 5 S08`: a tiny moving strip, to check the movement first. `sheet2.py`: a contact sheet.
- **Business Meh and his arms:** he moves them all the time when he talks (`wavy()`), and never reaches for anything that is not directly in his hands. Keep it that way.
- `wash()` in `shots.py`: something the slime picks up, carries to the front edge and pours over. `sail()` and `adrift()`: things that float.
- Slime: `sheets` is what lies on the table or fills the room, `curtain` is what runs down from the front edge (`wash.Curtain`, in tongues, not in a sheet), `weep` is everything on his face (`jet` for the big moments), `goo` is what lands on the others.
- `wash.py`: `house()` is the front of the Zebra's house from Nobody in My House at table size, with nothing downloaded. `lot()` is his front garden without it.
- `cuts.py`: which pieces of older recordings make up a line. Run it after copying those recordings into `vo/`.
- `actor.py`: people who sit still get their motion capture averaged over a quarter of a second (`Actor.still`). A hitch of 8 mm in the recording showed as a twitch in every close-up of Business Meh.
- **Reflections:** with `denoising_prefilter='NONE'` the table top turns grainy. `FAST` is clean and costs next to nothing.
- **The assistant's shots** have a stronger `key`: against the window her face was too dark for a phone.
- Sound: `mix.py out/mix.wav`, then `story.py out/storyboard.jpg` and `join.sh`, which adds the title, the two distance captions and the end card. `SRC=out/preview OUT=out/off-the-table-preview.mp4 WH=768x432 BR=1000 bash film/join.sh` made the preview. The mix is at -14 LUFS and prints how far each line is above everything else.
- `hearmix.py out/mix.wav [phone]`: two speech recognisers listen to every line in the finished mix, also as a phone's small speaker in a noisy room. They got every line right in the finished film, apart from the name Meh and the Ooh, which they do not know. Nobody has checked the music and the effects by ear yet.
