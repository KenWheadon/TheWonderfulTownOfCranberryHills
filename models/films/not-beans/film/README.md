# Notes from the build

Built on the Shrimp Dance code, with the Zebra, his house and his music from Nobody's in My House. `market.py`, `cast3.py`, `strut.py` and the tools for listening are new here.

- **Order.** Lines with `models/tools/record_line.py`, `film.py board`, `story.py`, `motion_queue.sh S01 S02 ...`, `mix.py ../out/mix.wav`, `render_queue.sh S01 S02 ...`, `join.sh`.
- **Look at every shot in motion before the long render.** `motion_queue.sh` makes every sixth picture, very small, for all the shots in a few minutes. It finds heads that walk out of the frame and shots that only fail on their first picture.
- **What a picture costs.** His coat is 124,000 blades of fur, so a picture is about 8 to 14 seconds of one processor. 2 samples look the same as 4 once cleaned up, as long as the cleaning stays on HIGH with the FAST prefilter, and the light tree adds a fifth to the time in the shop and shows no difference.
- **The till.** `scr=` in `st` picks what the screens show at the start, `screen()` in `shots.py` changes it when something beeps. The screens are pictures made in `market.py`.
- **Night** is not in the film any more, but the shop can still do it: `day=0` in the aisle, and `lamps` to switch the tubes off one after another. The Zebra's glasses need something light to reflect, or his face goes black.
- **His cane stays out of the shot when he uses both hands:** `cane=0`.
- **Under the rug** he is not there at all: `market.ghost()` is a rug with a shape under it.
- **"Ma'am? Ma'am?" was heard as "Amen".** "Excuse me, ma'am?" is heard right.
- **Listening.** `hearlines.py` has two speech recognisers listen to every line alone, `hear.py ../out/mix.wav` to every shot in the finished sound. Both need `pip install sherpa-onnx` and the two models that Lunch Ends at Two names, unpacked in `speech/` in the workspace.
- **The sound gets louder when it is compressed.** The mix peaks at -1.2 dB and came out of AAC at +1.8, so `join.sh` holds it down a little first. Check the finished film, not only the mix.
- **Size.** The film here is `BR=1600 ./join.sh`.
- **Second cut.** Ken didn't see that the small thing on the belt was a padlock, or that his neck was being scanned. So there is a wall of padlocks (`market.locks()`), a big one with a tag on it (`padlock()`, `padtag()`), and a red beam that is really there and climbs his stripes (`beam()` in `shots.py`). A glow on the stripes alone was not enough.
- **Show the thing before anybody scans it.** And hold one picture of it with nothing else going on.
- **The last beans** (`soldout()`): the cans go in five bites, one for each beep of the till.
- **S26:** he says the line to the Unicorn, not to the camera, then puts both arms up. Straight at the camera his mouth is hidden under his nose and the smile is gone.
