# Chapter 18, HOUSE ARREST: hand-off

The last chapter of Volume 3 and of its closing arc. The number is not final.

**Rough pages, waiting for Ken's notes. The 300 dpi render is on hold: do not start it until Ken asks for it.**

Ken's story in his own words is in [VOLUME-3.md](../../VOLUME-3.md).

## Done

- [SCRIPT.md](SCRIPT.md): 44 pages with the cover, page by page, what is planted, and which lines are not Ken's.
- `arrest.py` (props: the cookie jar and its lid, cookies, the crayon hundred, the fridge, the hat on its peg, the loose hat, rope, handcuffs, a ruler, the ironing board, iron and shirt, crime scene tape, a newspaper, leaves, and `swirl()` and `gust()`, the wind as spaghetti), `home18.py` (the house: chapter 16's `house.py` with a street window, a fridge and a peg, and `gone=0..4` for how much the burglars have carried off), `scenes.py` (what stands where), `panels.py` (pages, panels, cameras), `letters.py` (every word and sound), `film.py` (who is who), `look18.py` (Shrimp Husband and Daniel), `review.py` (the light PDF), and the rules for `18` in `../film/ink.py`.
- Rough pages of the whole chapter, checked against the list in PANEL-GUIDE.md.

## How it is built

1. Make the workspace as in [chapter 17's hand-off](../film17/HANDOFF.md#how-it-is-built), with the folder `~/w/film18/`.
2. From `../film17/` take `lot.py`, `unicorn.py`, `daniel.json`, `town.py`, `park.py` and `nest.py`, from `../film16/` take `house.py`, then lay this folder over it. Add `unicorn.npz` and `bill.png` from Mane Street. Page 19 needs Mr. Finley: `~/w/av13/fin.blend` and `.json` from `../film13/avatars/bake_fin.py`.
3. `cd ~/w; SC=.4 W=3 N=1 sh film18/render.sh 1a 2a` draws and inks roughs, `SC=.4 python film18/page.py 01` letters a page. Without `SC` it is full size. All roughs take about ten minutes on four cores.
4. `PYTHONPATH=film18 python film18/review.py OUT.pdf SCRIPT.md` makes the PDF (it wants a folder `/tmp/pdf`).

## Rules of this chapter

- At home Salandra is on the left and he is on the right. In the parking lot they are on the left, the cart and the wind on the right.
- The burglars take a little more on every page: raise `gone`, never lower it. The jar, the peg and Chief Eel's chair stay.
- No hat and a red apron until page 23. The hat hangs on the peg by the front door until then.
- "He" for the wind, "it" for the cart.
- Chief Eel's suit is called `ChiefSuit`, or it shares a material with Shrimp Detective's coat and turns that black.
- A line break in an `fx()` stops the lettering. Use two.
- `trim.FIRST['18']` is 185, after chapter 17's 40 pages. It moves with the chapters before it and must stay odd.
