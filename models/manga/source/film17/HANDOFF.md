# Chapter 17, SHELF LIFE: hand-off

The second chapter of the closing arc of Volume 3: the grocery shopping. The number is not final.

**Rough pages, drawn again to Ken's notes of December 31, 2026, three times. Finished at 300 dpi on January 1, 2027: the pages are in [`pages/shelf-life`](../../pages/shelf-life), the inked panels in [`print-art/chapter-17`](../../print-art/chapter-17).**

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
- `trim.FIRST['17']` is 141, after chapter 16's 32 pages. It moves with the chapters before it and must stay odd.
- His thoughts are square caption boxes, never cloud balloons.
- `SH.tag(..., hot=1)` turns the unit price red, only when he reads it. The dollar amount is always black.
- His gun holds seven. The gun is the shared seven-shot one in `../film/revolver.py`. `opengun(n,k)` shows n cartridges in the cylinder and one going in. By the beans he has fired two, so page 19 tops it up.
- `tower()` is the ten-foot column of spaghetti on a cart, `towercart()` cart and tower, `SH.shelves(calm=1)` a quiet background, `opengun()` the open gun from chapter 13.
- `signscene2` leaves the sign's last line off and `signscene3` puts it back, with Todd beside the sign.
- A panel's `PT['hit']` or `PT['h0']`, `PT['h1']`... is what his shot hits: the red line in `letters.py` runs from the gun to it, and only that thing turns into spaghetti (`hit()`, `halfthing()`, `SH.pyramid(hit=)`).

## Round 3 is in Volume 3

Done January 1, 2027. The book takes the pages from [shelf-life-chapter-17-rough.pdf](../../shelf-life-chapter-17-rough.pdf) by itself; the chapter still has 40 pages (141 to 180).

- The case report and the man with the cart on the residents page are cut from the new pages 33 and 31 (`17/33`, `17/31` in `book-3/build/pages.py`). If either page is drawn again, look at those two crops. `plain=` in the case report paints over the tail of the balloon.
- BYUU is off the noises pages.
- The number of shots he fires in the chapter is twenty-four since Ken's print review: seven go into the man with the cart, not one.

## Ken's print review, January 1, 2027

- Items 14 and 15, and the caption of page 29 (item 13), are in: pages 29, 34, 35 and 39 are new, the other 36 are the files they were.
- He has broken down before he shoots: `BROKE` and the face `broken`, and `weep()` puts a tear under each of his eyes. He loads seven, and page 35 has seven BANGs and seven red lines (`SEVEN`), all into the man.
- The unicorn cries only on the side we see: one tear far away, three close up, none touching.
