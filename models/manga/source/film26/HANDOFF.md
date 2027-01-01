# Chapter 26, OPEN HOUSE: hand-off

The second chapter of Volume 5. Rough pages of the first version, 34 with the cover. Nothing is rendered at 300 dpi: that waits until Ken asks.

## Files

- [SCRIPT.md](SCRIPT.md): page by page, what is planted, and what is not from Ken.
- `open26.py`: the rooms (`room()`, `wall()`), paper that comes off (`torn()`, `band()`), the cupboard and the drawers, the door frame with the pencil marks (`post()`), a shot in a wall (`burst26()`), the house without its front (`opened()`), the letters.
- `scenes.py`: what stands where. `C_()` puts one of the crab family in a picture, and `S_()` takes his shoes off every time.
- `panels.py`, `letters.py`, `review.py`, `sheet26.py`: as in chapter 25. The crayon drawing is `crayon_()` in `letters.py`, drawn on the wall at lettering.

## How it is built

1. Make chapter 25's workspace, `~/w/film25`, by [its hand-off](../film25/HANDOFF.md#how-it-is-built).
2. `sh setup.sh` in this folder makes `~/w/film26`. Run it again after every change here.
3. `SC=.4 W=4 N=2 sh ~/w/film26/render.sh 1a 2a` draws and inks roughs, `SC=.4 .venv/bin/python film26/page.py 01` letters a page.
4. `cd ~/w/film26; ../.venv/bin/python review.py OUT.pdf SCRIPT.md`

Its first page is book page 41 (`FIRST` in `trim.py`), and it ends on 74, so chapter 27 starts on 75.

## Good to know

- **The drawing has to match chapter 27:** a big shrimp in a hat with a gun, a small one in the same hat. His father is not in any photograph there, so this is the only picture of him.
- The pencil marks stop at his own height. In page 9 the last one shows just above his hat.
- He is in his socks until somebody gives him shoes.
