# Chapter 17, SHELF LIFE: hand-off

The second chapter of the closing arc of Volume 3: the grocery shopping. The number is not final.

**Rough pages, waiting for Ken's notes. The 300 dpi render is on hold: do not start it until Ken asks for it.**

Ken's story in his own words is in [VOLUME-3.md](../../VOLUME-3.md).

## Done

- [SCRIPT.md](SCRIPT.md): 36 pages with the cover, page by page, what is planted, and which lines are not Ken's.
- `lot.py` (the market from outside, the parking lot, carts, the cart return, cars, Daniel and the unicorn for ink, the red apron), `shop.py` (shelves, price tags, ketchup, eggs, spaghetti boxes, the pyramid of beans, spaghetti on a shelf, the shopping list), `scenes.py` (what stands where), `panels.py` (pages, panels, cameras), `letters.py` (every word and sound), `film.py` (who is who), `review.py` (the light PDF), and the ink rules for `17` and `18` in `../film/ink.py`. Chapter 18 uses `lot.py` too, so keep its names.
- `town.py`, `park.py` and `nest.py` are copies of chapter 13's, `nana.py` is Business Meh's, `unicorn.py` and `daniel.json` (its `cast.json`) are Mane Street's.
- Rough pages of the whole chapter, checked against the list in PANEL-GUIDE.md.

## How it is built

1. `setup_film.py root-cause --to ~/w`. Then `second-opinion`, `mane-street`, `the-bowl` and `noise-complaint`, each to a folder of its own, and copy their `dl/`, `ext/` and `bvh/` into `~/w`.
2. Make `~/w/film17/` from Root Cause's film. Lay the shared scripts from `source/film/` over it (not its `film.py`, `panels.py` and `letters.py`), then this folder. Add `unicorn.npz` and `bill.png` from Mane Street, and put `source/fonts/` at `~/w/fonts/`.
3. `cd ~/w; SC=.4 W=4 sh film17/render.sh 1a 1b` draws and inks roughs, `SC=.4 python film17/page.py 01` letters a page. Without `SC` it is full size. All 74 roughs take about eight minutes on four cores.

## Rules of this chapter

- In the shop he is on the left, the goods and the staff are on the right. In the parking lot he is on the left and Daniel is on the right.
- He shoots the price that is the worse deal: the small ketchup, the big eggs, the big spaghetti.
- The sums on the tags are right. Check them again if a price changes.
- The gust is plain to see, but nobody mentions it, and he does not notice it.
- Home is chapter 16's room: copy `house.py` from `../film16/` into the build. The tones of its paper and floor are `HOUSE` in `scenes.py`.
- He wears no hat, and a red apron over his coat. The hat hangs on the hook at home.
- The last cart sticks out by .15 m, half a foot (`OUT` in `scenes.py`), and stays that way to the last page.
- `trim.FIRST['17']` is 145, after chapter 16's 32 pages. It moves with the chapters before it and must stay odd.
