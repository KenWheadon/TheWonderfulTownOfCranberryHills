# Off the Table: how to render it again
`setup_film.py off-the-table` puts everything in place. The shell scripts expect a virtual environment called `venv` in the workspace, and a folder `log`.
- `shots.py`: the shot list. Change one shot, delete its folder under `out/`, render again. Business Meh sits at the left end of the table, Gold Suit Man at the right, and things are pushed off the front edge, towards the camera.
- `film.py MODE --shot S01`: `board` is stills, `preview` 768x432 with 4 samples (about 6 seconds a picture on one core), `draft` 1280x720, `final` 1920x1080. Pictures on disk are kept.
- `render.sh preview 4 S01 S02`: several shots at once, one core each. `brd.sh 768x432 S01 S02`: storyboard pictures. `strips.sh 5 S08`: a tiny moving strip, to check the movement first. `sheet2.py`: a contact sheet.
- `paw()` in `shots.py`: a paw that rises, comes down behind a thing, follows it to the edge and goes home. Give it the same keys as the thing (`PEN_K`, `CASE_K`, `SIGN_K`) and the two stay together. `off()` is the push and the fall.
- `deal.py`: `Limb` is an arm or a leg that moves by itself, fingers included (it drums, it hangs on to the edge). `Whole` is his bust, his body or his head, put anywhere. `keep('armR')` builds one part.
- `heap()` in `film.py`: the floor at the end, with everything that fell and the cat asleep on it.
- `actor.py`: people who sit still get their motion capture averaged over a quarter of a second (`Actor.still`). A hitch of 8 mm in the recording showed as a twitch in every close-up of Business Meh.
- When a loose part comes and goes in a shot (`show`), give the shot `full=1`, or the moving part of the picture is measured too small and the leg is cut off.
- **Reflections:** with `denoising_prefilter='NONE'` the table top turns grainy. `FAST` is clean and costs next to nothing.
- **The assistant's shots** have `key=4.5`: against the window her face was too dark for a phone.
- Sound: `mix.py out/mix.wav`, then `story.py out/storyboard.jpg` and `join.sh`, which adds the title and the end card. `SRC=out/preview OUT=out/off-the-table-preview.mp4 WH=768x432 BR=1000 bash film/join.sh` made the preview. The mix is at -14 LUFS and prints how far each line is above everything else.
- `hearmix.py out/mix.wav [phone]`: two speech recognisers listen to every line in the finished mix. They got every line right, also as a phone's small speaker in a noisy room, apart from the name Meh, which they do not know. "Item one." was not understood, so the film opens on "Good morning." Nobody has checked the music and the effects by ear yet.
