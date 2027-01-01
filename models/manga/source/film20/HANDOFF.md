# Chapter 20, BANK RUN: hand-off

The second chapter of Volume 4. Rough pages of the first version, 36 with the cover. Nothing is rendered at 300 dpi: that waits until Ken asks.

## Files

- [SCRIPT.md](SCRIPT.md): page by page, what is planted, and what is not from Ken.
- `bank20.py`: First National Bank. `bank(M, pose)` is the building, and with a pose it stands on its columns (`up`, `run`, `run2`, `limp`, `kneel`, `sat`). `noodleleg()` is the leg he shot. `hall(price, down)` is the inside, `ticker()` the board, `wall400()` the savings, `country()` the land outside the town.
- `scenes.py`: what stands where. It starts from chapter 19's. `teller()` is the three of them at the counter.
- `panels.py` (pages and cameras), `letters.py` (words and sounds), `review.py` (the light PDF), `sheet20.py` (pages side by side, for checking).

## How it is built

1. Make chapter 19's workspace, `~/w/film19`, by [its hand-off](../film19/HANDOFF.md#how-it-is-built).
2. The run is a motion clip that chapter 19 does not use. Put [09_01.bvh](https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/009/09_01.bvh) in `~/w/cmu/data/009/`.
3. `sh setup.sh` in this folder makes `~/w/film20`. Run it again after every change here.
4. `SC=.4 W=4 N=3 sh ~/w/film20/render.sh 1a 2a` draws and inks roughs, `SC=.4 .venv/bin/python film20/page.py 01` letters a page. All 65 panels take about five minutes on four cores.
5. `cd ~/w/film20; ../.venv/bin/python review.py OUT.pdf SCRIPT.md`

Its ink rules are chapter 18's. Its first page is book page 45 (`FIRST` in `trim.py`).

## Good to know

- **The grille** is only on the far side of Brenda's window. On the near side its bars hide her.
- **A tall page with a big thing on the ground** needs a low camera that looks high up, or half the page is road.
- New noises: CREAK, THOOM, FWUMP, STAMP. They need their lines if the volume gets a page of noises.
