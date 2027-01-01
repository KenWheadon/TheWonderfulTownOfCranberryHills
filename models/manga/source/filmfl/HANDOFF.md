# FLOPPY BUSINESS, the bonus comic of Volume 3: hand-off

**State:** script and rough pages, December 29, 2026: [the rough PDF](../../floppy-business-bonus-rough.pdf). The creator approved the roughs the same day. Pages 13 to 15 were drawn again on January 1, 2027, to the creator's one note: every day, the limb he has lost has to be on the table in front of Shrimp Detective. Finished at 300 dpi on January 1, 2027: the pages are in [`pages/floppy-business`](../../pages/floppy-business), the inked panels in [`print-art/floppy-business`](../../print-art/floppy-business). It is on pages 229 to 244 of [Volume 3](../../book-3/TODO.md).

- `bern.py`: the restaurant, its price boards, tables, plates and noodles, the price chart, the waiter, the owner (`bernard()`, new), Gold Suit Man with parts missing (`gold1` one arm, `gold2` no arms, `gold3` one leg too, `goldh` the head) and any of his arms or legs by itself (`limb('armR', M)`; `arm(M)` is the left arm of page 12) on a long black dish (`platter()`), or a white sleeve is lost on the white cloth.
- `panels.py`: pages, panels, cameras. `letters.py`: every word and sound. `review.py`: the light PDF.
- It is drawn like chapter 15: `BOOK` is `fl`, and `comic.py` and `ink.py` turn that into `15`. All panels have `town=1`. Since December 31 `ink.py` makes his jacket white for chapter 15; the `flat` line at the end of `panels.py` keeps it grey here, as on the approved pages.

## Build it

1. Set up `~/w/film15` with [chapter 15's steps](../film15/HANDOFF.md#build-it), and `business-is-good` and `duck-machine` as it says there for other films. `bash filmfl/setup.sh` from `source/` then makes `~/w/filmfl`.
2. `cd ~/w; SC=.4 W=4 N=1 bash filmfl/render.sh $(.venv/bin/python filmfl/panels.py)`, then `SC=.4 .venv/bin/python filmfl/page.py`, then `mkdir -p /tmp/pdf; PYTHONPATH=filmfl python filmfl/review.py OUT.pdf SCRIPT.md`.

`TH` is the height of the table top. `H_` in `panels.py` is the height of the page: mixing them up puts the food in the sky.

`served(k)` in `panels.py` puts today's limb in front of him: Tuesday `armL`, Wednesday `armR`, Thursday `legL`, Friday `legR` with the head on its plate. It has to be the one that `gold1`, `gold2`, `gold3` and `goldh` have just lost.

One page changed: `python book-3/build/swap_pages.py floppy-business-bonus-rough.pdf 14=~/w/roughpagesfl/14.png` from `models/manga` puts it into the rough PDF.
