# FLOPPY BUSINESS, the bonus comic of Volume 3: hand-off

**State:** script and rough pages, December 29, 2026: [the rough PDF](../../floppy-business-bonus-rough.pdf). The creator approved the roughs the same day. Do not start the 300 dpi render until they ask for it. It is on pages 229 to 244 of [Volume 3](../../book-3/TODO.md).

- `bern.py`: the restaurant, its price boards, tables, plates and noodles, the price chart, the waiter, the owner (`bernard()`, new), Gold Suit Man with parts missing (`gold1` one arm, `gold2` no arms, `gold3` one leg too, `goldh` the head) and his arm by itself (`arm(M)`).
- `panels.py`: pages, panels, cameras. `letters.py`: every word and sound. `review.py`: the light PDF.
- It is drawn like chapter 15: `BOOK` is `fl`, and `comic.py` and `ink.py` turn that into `15`. All panels have `town=1`.

## Build it

1. Set up `~/w/film15` with [chapter 15's steps](../film15/HANDOFF.md#build-it), and `business-is-good` and `duck-machine` as it says there for other films. `bash filmfl/setup.sh` from `source/` then makes `~/w/filmfl`.
2. `cd ~/w; SC=.4 W=4 N=1 bash filmfl/render.sh $(.venv/bin/python filmfl/panels.py)`, then `SC=.4 .venv/bin/python filmfl/page.py`, then `mkdir -p /tmp/pdf; PYTHONPATH=filmfl python filmfl/review.py OUT.pdf SCRIPT.md`.

`TH` is the height of the table top. `H_` in `panels.py` is the height of the page: mixing them up puts the food in the sky.
