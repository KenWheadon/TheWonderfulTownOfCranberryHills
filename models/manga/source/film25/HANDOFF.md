# Chapter 25, EVERYTHING MUST GO: hand-off

The first chapter of Volume 5. Rough pages of the first version, 36 with the cover. Nothing is rendered at 300 dpi: that waits until Ken asks.

## Files

- [SCRIPT.md](SCRIPT.md): page by page, what is planted, and what is not from Ken.
- `sale25.py`: houses from the street (`home()`), the lawn of the memory by day (`lawnday()`), a table with things for sale, garages for sale, the pole (`pole(full)`), one sheet (`poster()`), many sheets (`sheets()`), a wall with a hole in it (`holed()`), grass close up, the paddling pool.
- `scenes.py`: what stands where. It starts from chapter 24's. `load25(s,n)` is what Salandra has bought so far, `deal()` is him and somebody who sells, `socks()` takes their shoes off.
- `panels.py`, `letters.py`, `review.py`, `sheet25.py`: as in chapter 24.

## How it is built

1. Make chapter 24's workspace, `~/w/film24`, by [its hand-off](../film24/HANDOFF.md#how-it-is-built).
2. `sh setup.sh` in this folder makes `~/w/film25`. Run it again after every change here.
3. `SC=.4 W=4 N=2 sh ~/w/film25/render.sh 1a 2a` draws and inks roughs, `SC=.4 .venv/bin/python film25/page.py 01` letters a page. All 69 panels take about six minutes on four cores.
4. `cd ~/w/film25; ../.venv/bin/python review.py OUT.pdf SCRIPT.md`

**The whole chain from nothing**, which took about five minutes on January 1, 2027. Chapters 17 and 18 need Root Cause as the base (`setup_film.py root-cause --to ~/w`) and `dl/`, `ext/` and `bvh/` of Second Opinion, Mane Street, The Bowl and Noise Complaint. Then `film17` is Root Cause's film, the shared scripts and chapter 17's folder; `film18` is `film17` without its `film.py`, `panels.py`, `letters.py` and `scenes.py`, with `house.py` from chapter 16 and chapter 18's folder. From there each chapter's `setup.sh` makes the next. Mr. Finley's baked files (`~/w/av13/`) are only needed for pictures with him in them: not for this chapter, but for 28.

Its ink rules are chapter 18's. Its first page is book page 5 (`FIRST` in `trim.py`), and it ends on 40, so chapter 26 starts on 41.

## Good to know

- **Page 35 is Family Style's page 37 by day:** the same camera, the same table, the same place for him. `dayhouse()` has the outline of the black house in `family24.lawn()`. Chapter 26 happens in this house, so keep its door in the middle, its two windows and its shutters.
- Many sheets go through `sheets()`, which makes three meshes. With one object for each sheet, the heap took five minutes instead of twelve seconds.
- The man who sells garages is the booth barker in a grey suit, so that nobody takes him for a robber.
- New noises: RIP, TOK, SPLASH.
