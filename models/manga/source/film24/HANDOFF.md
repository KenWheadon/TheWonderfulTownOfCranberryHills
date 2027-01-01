# Chapter 24, FAMILY STYLE: hand-off

The last chapter of Volume 4. Rough pages of the first version, 40 with the cover. Nothing is rendered at 300 dpi: that waits until Ken asks.

## Files

- [SCRIPT.md](SCRIPT.md): page by page, what is planted, and what is not from Ken.
- `family24.py`: the relatives (`MAKE`), `snap()` a small photograph, `lair()` Melikoi's office, `corridor()` its door, `board()` the wall with the string, `cup()`, `album()`, `wallet()`, `guntag()`, and `lawn()` the memory.
- `scenes.py`: what stands where. It starts from chapter 23's. `two_()` is the two of them on the couch, `ph_...` are the photographs, `home24()` is their house with the furniture back.
- `panels.py` (pages and cameras), `letters.py` (words and sounds, and `PHOTO()`, the white edge and corners of a photograph), `review.py` (the light PDF), `sheet24.py` (pages side by side, for checking).

## How it is built

1. Make chapter 23's workspace, `~/w/film23`, by [its hand-off](../film23/HANDOFF.md#how-it-is-built).
2. `sh setup.sh` in this folder makes `~/w/film24`. Run it again after every change here. Melikoi's mother and Melikoi as a boy come from Fresh Pasta (`pasta.py`), with that film's `shrimp.py` under the name `shrimp_fp.py`.
3. `SC=.4 W=4 N=2 sh ~/w/film24/render.sh 1a 2a` draws and inks roughs, `SC=.4 .venv/bin/python film24/page.py 01` letters a page. All 79 panels take about seven minutes on four cores.
4. `cd ~/w/film24; ../.venv/bin/python review.py OUT.pdf SCRIPT.md`

Its ink rules are chapter 18's, with blue for Melikoi and his mother. Its first page is book page 183 (`FIRST` in `trim.py`), and it ends on 222.

## Good to know

- **The house on page 39 must stay a black shape.** It is the question of the next volume: no name, no face, nothing that a reader could recognize.
- **The two dads are shrimps and absent** (Ken). Their photographs, pages 11 and 18, show who is left, and `snap(kind='e')` on the wall is an empty one. Who they are is open: do not hint that they are the same person.
- **The grandmother's head stays out of her picture.** That is why she is tall.
- The gun makes his spaghetti, and Melikoi's comes from his eyes. That is settled (Ken), and only whose house the gun came from is open.
- New noise: FZZZZT. It needs its line if the volume gets a page of noises.
