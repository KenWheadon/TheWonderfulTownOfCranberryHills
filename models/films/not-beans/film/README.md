# Notes from the build

Built on the Shrimp Dance code, with the Zebra, his house and his music from Nobody's in My House. `market.py`, `cast3.py`, `strut.py` and the tools for listening are new here.

- **Order.** Lines with `models/tools/record_line.py`, `film.py board`, `story.py`, `motion_queue.sh S01 S02 ...`, `mix.py ../out/mix.wav`, `render_queue.sh S01 S02 ...`, `join.sh`.
- **Look at every shot in motion before the long render.** `motion_queue.sh` makes every sixth picture, very small, for all 41 shots in a few minutes. It found a head that walked out of the frame in S15, a Unicorn without a head in S32 and three shots that only failed on their first picture.
- **What a picture costs.** His coat is 124,000 blades of fur, so a picture is about 8 to 14 seconds of one processor. 2 samples look the same as 4 once cleaned up, as long as the cleaning stays on HIGH with the FAST prefilter, and the light tree adds a fifth to the time in the shop and shows no difference.
- **The till.** `scr=` in `st` picks what the screens show at the start, `screen()` in `shots.py` changes it when something beeps. The screens are pictures made in `market.py`.
- **Night.** `day=0` in the aisle, and `lamps` to switch the tubes off one after another. The Zebra's glasses need something light to reflect, or his face goes black.
- **His cane stays out of the shot when he uses both hands:** `cane=0`.
- **Under the rug** he is not there at all: `market.ghost()` is a rug with a shape under it.
- **On the Unicorn's back** he stands in the bag, and the bag follows its back through the gallop (`_bag`, `_fl` in `shots.py`).
- **"Ma'am? Ma'am?" was heard as "Amen".** "Excuse me, ma'am?" is heard right.
- **A voice through a door still needs its S.** Filtered too low, "I'm not beans" was heard as "I'm not beat". `indoors()` in `mix.py` keeps a third of what is above 2400 Hz.
- **Listening.** `hearlines.py` has two speech recognisers listen to every line alone, `hear.py ../out/mix.wav` to every shot in the finished sound. Both need `pip install sherpa-onnx` and the two models that Lunch Ends at Two names, unpacked in `speech/` in the workspace.
- **The can opener has its name on it**, because at this size a can opener in a unicorn's teeth is a red box. `opener(1.7)` in `market.py` is the big one it holds.
- **The sound gets louder when it is compressed.** The mix peaks at -1.2 dB and came out of AAC at +1.8, so `join.sh` holds it down a little first. Check the finished film, not only the mix.
- **Size.** The film here is `BR=1600 ./join.sh`.
