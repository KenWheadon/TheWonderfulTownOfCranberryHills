# Chapter 19, SOME ASSEMBLY REQUIRED: hand-off

The first chapter of Volume 4. Rough pages of the first version, 40 with the cover. Nothing is rendered at 300 dpi: that waits until Ken asks.

## Files

- [SCRIPT.md](SCRIPT.md): page by page, what is planted, and what is not from Ken.
- `store.py`: the sets and the furniture. The empty room, the store from outside, the hall with its arrows, show rooms, the warehouse, the till, the trolley (`trolley(M, 1..6)` is how much is on it), couches, bed, clock, book case, flat-pack, the little key, the card.
- `scenes.py`: what stands where. It starts from chapter 18's. `floorpair()` is the two of them on the rug, `chief()` is Chief Eel on the floor.
- `crew.py`: `staff(0..6)`, chapter 18's seven robbers in the store's apron. The cashier is number 3.
- `film.py`: chapter 18's, with the new people added.
- `panels.py` (pages and cameras), `letters.py` (words, sounds, and the drawing on the instruction sheet: `onsheet(steps)`), `review.py` (the light PDF), `sheet19.py` (pages side by side, for checking).

## How it is built

1. Make chapter 18's workspace, `~/w/film18`, by [its hand-off](../film18/HANDOFF.md#how-it-is-built). `shop.py`, `beanlady.py` and `nana.py` come from `../film17/`.
2. `sh setup.sh` in this folder makes `~/w/film19`. Run it again after every change here.
3. `SC=.4 W=4 N=3 sh ~/w/film19/render.sh 1a 2a` draws and inks roughs, `SC=.4 .venv/bin/python film19/page.py 01` letters a page. All 71 panels take about five minutes on four cores.
4. `cd ~/w/film19; ../.venv/bin/python review.py OUT.pdf SCRIPT.md`

Its ink rules are chapter 18's (`BOOK` in `('18','19')` in `ink.py`). Its first page is book page 5 (`FIRST` in `trim.py`).

## Good to know

- **Leave room for the balloons:** aim the camera at the mouths or a little above them (`look` z 1.4 to 1.6 for two people who stand), and the heads sit low enough.
- **Half a flat thing:** `melt` takes away whole faces, so cut a flat face up first with `fine()`.
- New noises: RIIIING, SHLORP, HOP. They need their lines if the volume gets a page of noises.
