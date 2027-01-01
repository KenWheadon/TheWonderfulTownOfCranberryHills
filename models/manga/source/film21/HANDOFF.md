# Chapter 21, ODD JOBS: hand-off

The third chapter of Volume 4. Rough pages of the first version, 36 with the cover. Nothing is rendered at 300 dpi: that waits until Ken asks.

## Files

- [SCRIPT.md](SCRIPT.md): page by page, what is planted, and what is not from Ken.
- `jobs21.py`: the things he works with. `tower()` is his pay, `jobboard()` the notices, `chains()`, `stopsign()`, `zebra()` the crossing, `museum(have, hour)` with what is still in it, `marble()` turns a person into a statue, `snail()`, `torch()`, `clip()`, `rolled()` the rug.
- `scenes.py`: what stands where. It starts from chapter 20's. `paid()` puts the burgers in his hands.
- `panels.py` (pages and cameras), `letters.py` (words and sounds), `review.py` (the light PDF), `sheet21.py` (pages side by side, for checking).

## How it is built

1. Make chapter 20's workspace, `~/w/film20`, by [its hand-off](../film20/HANDOFF.md#how-it-is-built).
2. Mr. Finley needs the avatar files of the film in `~/w/av13/`, as chapter 13 does.
3. `sh setup.sh` in this folder makes `~/w/film21`. It also fetches the Snail and the loot from the film Business Is Good. Run it again after every change here.
4. `SC=.4 W=4 N=3 sh ~/w/film21/render.sh 1a 2a` draws and inks roughs, `SC=.4 .venv/bin/python film21/page.py 01` letters a page. All 64 panels take about five minutes on four cores.
5. `cd ~/w/film21; ../.venv/bin/python review.py OUT.pdf SCRIPT.md`

Its ink rules are chapter 18's. Its first page is book page 81 (`FIRST` in `trim.py`).

## Good to know

- **The tower of burgers hides his face.** `paid(dx=.2)` holds it beside him. Only on page 28 is it meant to be in the way.
- **Their front door** opens to the inside with `frontopen()`. With the leaf to the outside nobody in the door can be seen.
- New noises: SQUEAK, VROOOM, FWOOOSH. They need their lines if the volume gets a page of noises.
