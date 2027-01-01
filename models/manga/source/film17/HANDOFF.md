# Chapter 17, SHELF LIFE: hand-off

The second chapter of the closing arc of Volume 3: the grocery shopping. The number is not final.

**Rough pages, drawn again to Ken's notes of December 31, 2026, three times. The 300 dpi render is on hold: do not start it until Ken asks for it.**

Ken's story in his own words is in [VOLUME-3.md](../../VOLUME-3.md).

## Done

- [SCRIPT.md](SCRIPT.md): 40 pages with the cover, page by page, what is planted, and which lines are not Ken's.
- `lot.py` (the market from outside, the parking lot, carts, the cart return, cars, Daniel and the unicorn for ink, the red apron), `shop.py` (shelves, price tags, ketchup, eggs, spaghetti boxes, the pyramid of beans, spaghetti on a shelf, the shopping list), `scenes.py` (what stands where), `panels.py` (pages, panels, cameras), `letters.py` (every word and sound), `film.py` (who is who), `review.py` (the light PDF), and the ink rules for `17` and `18` in `../film/ink.py`. Chapter 18 uses `lot.py` too, so keep its names.
- `beanlady.py`: Bean Can Woman from Not Beans in a can of her own. The body is that film's, the can is new.
- `town.py`, `park.py` and `nest.py` are copies of chapter 13's, `nana.py` is Business Meh's, `unicorn.py` and `daniel.json` (its `cast.json`) are Mane Street's.
- Rough pages of the whole chapter, checked against the list in PANEL-GUIDE.md.

## How it is built

1. `setup_film.py root-cause --to ~/w`. Then `second-opinion`, `mane-street`, `the-bowl` and `noise-complaint`, each to a folder of its own, and copy their `dl/`, `ext/` and `bvh/` into `~/w`.
2. Make `~/w/film17/` from Root Cause's film. Lay the shared scripts from `source/film/` over it (not its `film.py`, `panels.py` and `letters.py`), then this folder. Add `unicorn.npz` and `bill.png` from Mane Street, and put `source/fonts/` at `~/w/fonts/`.
3. `cd ~/w; SC=.4 W=4 sh film17/render.sh 1a 1b` draws and inks roughs, `SC=.4 python film17/page.py 01` letters a page. Without `SC` it is full size. All 89 roughs take about eight minutes on four cores.

## Rules of this chapter

- In the shop he is on the left, the goods and the staff are on the right. In the parking lot he is on the left and Daniel is on the right.
- He shoots the price that is the worse deal: the small ketchup, the thirteenth egg, the big spaghetti. What he shoots goes into his cart, which gets fuller (`cartby(load=)`).
- The sums on the tags are right. Check them again if a price changes.
- The gust is plain to see, but nobody mentions it, and he does not notice it.
- Home is chapter 16's room: copy `house.py` from `../film16/` into the build. The tones of its paper and floor are `HOUSE` in `scenes.py`.
- He wears no hat, and a red apron over his coat. The hat hangs on the hook at home.
- The shop is Extreme Big Market. The red line on the ground (`LINE`) is where the cart return ends: the last cart's wheels stand just inside it, then just outside.
- Daniel is shot on the way back to his car, so the heap is at `DP`, not at the cart return. No $100 bill any more.
- In `goods()`, `shot='a'` is spaghetti on the shelf, `shot='A'` is gone from it, `shot='x'` is only the thirteenth egg.
- No Japanese sound effects in this chapter any more: the wind on page 32 is drawn lines.
- The last cart sticks out by .15 m, half a foot (`OUT` in `scenes.py`), and stays that way to the last page.
- `trim.FIRST['17']` is 139, after chapter 16's 32 pages. It moves with the chapters before it and must stay odd.
- His thoughts are square caption boxes, never cloud balloons.
- `SH.tag(..., hot=1)` turns the unit price red, only when he reads it. The dollar amount is always black.
- His gun holds seven. The gun is the shared seven-shot one in `../film/revolver.py`. `opengun(n,k)` shows n cartridges in the cylinder and one going in. By the beans he has fired two, so page 19 tops it up.
- `tower()` is the ten-foot column of spaghetti on a cart, `towercart()` cart and tower, `SH.shelves(calm=1)` a quiet background, `opengun()` the open gun from chapter 13.
- `signscene2` leaves the sign's last line off and `signscene3` puts it back, with Todd beside the sign.
- A panel's `PT['hit']` or `PT['h0']`, `PT['h1']`... is what his shot hits: the red line in `letters.py` runs from the gun to it, and only that thing turns into spaghetti (`hit()`, `halfthing()`, `SH.pyramid(hit=)`).

## Not done: putting round 3 into Volume 3

Ken left this to someone else, so nothing in `book-3/` was changed with round 3. The chapter still has 40 pages (139 to 178) with the same pages in the same places. For whoever combines them:

- The pages to swap in are the ones in [shelf-life-chapter-17-rough.pdf](../../shelf-life-chapter-17-rough.pdf).
- The book's own pages borrow pictures from pages 31 and 33 here (`17/31`, `17/33` in `book-3/build/pages.py`): draw them again.
- The noises pages list BYUU ("Nothing. Just the wind."), and this chapter has no BYUU now, so that entry has no page to point at. Take it out first.
- The number of shots he fires in the chapter is the same, eighteen.
