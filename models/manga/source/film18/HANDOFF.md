# Chapter 18, HOUSE ARREST: hand-off

The last chapter of Volume 3 and of its closing arc. The number is not final.

**Rough pages of the third version: Ken's beat sheet and round 2 notes of December 31, 2026** ([REVIEW-NOTES.md](../../book-3/REVIEW-NOTES.md), Case 18). No 300 dpi render until Ken asks for it.

## Done

- [SCRIPT.md](SCRIPT.md): 48 pages with the cover, page by page, what is planted, and what was added to Ken's lines.
- `corner.py` (the corner store from outside and inside, its till, Deb the cashier, milk, eggs, the bills, the shop basket, and the car seen through the shop window with the gun on its dashboard), `arrest.py` (props: the cookie jar, also open with the gun in it, the grocery list, cookies, the hat on its peg, the loose hat, rope, the ironing board, iron and shirt, a sheet of paper, leaves, and `swirl()` and `gust()`, the wind as spaghetti), `home18.py` (the house: chapter 16's `house.py` with a street window, a fridge and a peg, and `gone=0..4` for how much the robbers have carried off), `scenes.py` (what stands where), `panels.py` (pages, panels, cameras), `letters.py` (every word and sound), `film.py` (who is who), `look18.py` (Shrimp Detective at home and Daniel), `review.py` (the light PDF), and the rules for `18` in `../film/ink.py`.
- Rough pages of the whole chapter, checked against the list in PANEL-GUIDE.md.

## How it is built

1. Make the workspace as in [chapter 17's hand-off](../film17/HANDOFF.md#how-it-is-built), with the folder `~/w/film18/`.
2. From `../film17/` take `lot.py`, `unicorn.py`, `daniel.json`, `town.py`, `park.py` and `nest.py`, from `../film16/` take `house.py`, then lay this folder over it. Add `unicorn.npz` and `bill.png` from Mane Street.
3. `cd ~/w; SC=.4 W=3 N=1 sh film18/render.sh 1a 2a` draws and inks roughs, `SC=.4 python film18/page.py 01` letters a page. Without `SC` it is full size. All roughs take about ten minutes on four cores.
4. `PYTHONPATH=film18 python film18/review.py OUT.pdf SCRIPT.md` makes the PDF (it wants a folder `/tmp/pdf`).

## Rules of this chapter

- At home Salandra is on the left and he is on the right. In the parking lot they are on the left, the cart and the wind on the right.
- The robbers take a little more every day: raise `gone`, never lower it. The jar, the peg and Chief Eel's chair stay.
- No hat and a red apron until page 33. The hat hangs on the peg by the front door until then.
- His gun looks out of the cookie jar from page 12 to page 33.
- The gun that is not there (9, 10) is `scenes.ghost()`, points in the scene, and `letters.dotted()`, the dashes.
- `twerk()` is the step of the Farty Boys, `towercart()` is chapter 17's tower on a cart, `martspag()` is the spaghetti in the shape of the market with its sign. If the sign in `lot.front()` changes, change `martspag()` too.
- His gun holds seven bullets and he does not reload here: one shot on 43, six on 44.
- He only ever fires bullets. The cookie is on the gun, never in it.
- "It" for the wind and for the cart, as in Ken's lines.
- Chief Eel's suit is called `ChiefSuit`, or it shares a material with Shrimp Detective's coat and turns that black.
- A line break in an `fx()` stops the lettering. Use two.
- `trim.FIRST['18']` is 179, after chapter 17's 40 pages. It moves with the chapters before it and must stay odd.
