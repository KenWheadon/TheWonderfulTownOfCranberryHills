# Chapter 18, HOUSE ARREST: hand-off

The last chapter of Volume 3 and of its closing arc. The number is not final.

**Rough pages of the fourth version: Ken's beat sheet, round 2 and round 3 notes of December 31, 2026** ([REVIEW-NOTES.md](../../book-3/REVIEW-NOTES.md), Case 18). Finished at 300 dpi on January 1, 2027: the pages are in [`pages/house-arrest`](../../pages/house-arrest), the inked panels in [`print-art/chapter-18`](../../print-art/chapter-18).

## Done

- [SCRIPT.md](SCRIPT.md): 48 pages with the cover, page by page, what is planted, and what was added to Ken's lines.
- `corner.py` (the corner store from outside and inside, its till, Deb the cashier, milk, eggs, the bills, the shop basket, and the car seen through the shop window with the gun on its dashboard), `arrest.py` (props: the cookie jar, also open with the gun in it, the grocery list, cookies, the hat on its peg, the loose hat, rope, the ironing board, iron and shirt, a sheet of paper, leaves, and `swirl()` and `gust()`, the wind as spaghetti), `home18.py` (the house: chapter 16's `house.py` with a street window, a fridge and a peg, and `gone=0..4` for how much the robbers have carried off), `scenes.py` (what stands where), `panels.py` (pages, panels, cameras), `letters.py` (every word and sound), `film.py` (who is who), `look18.py` (Shrimp Detective at home, Daniel, robbers 3 to 6 and the third officer), `review.py` (the light PDF), and the rules for `18` in `../film/ink.py`.
- Rough pages of the whole chapter, checked against the list in PANEL-GUIDE.md.

## Round 3 (January 1, 2027)

All of Ken's round 3 notes for this chapter are in, at rough size, and the whole chapter is drawn again. What came new with them:

- His gun is the shared one, `../film/revolver.py`, everywhere: in his hand, in the jar, on the dashboard, and as the dotted outline.
- Nobody in a group is there twice: `look18.burglar(0..6)` are seven different robbers, `look18.cop3()` is the third officer.
- `page(..., inside=1)` keeps every word of a page inside its own panel. It uses `inside()` of `../film/page.py`, as chapter 15 does.
- `crawl()` is the robber half through the window, `justavisit()` the three of them at the table on page 23, `shaking()` the cart that trembles (its ghosts are `LtGhost` in `../film/ink.py`), `flyhat()` with `gone()` in `letters.py` the hat on page 39, `martspag()` the heap on the roof.
- "One more for dinner." and "Too far?" are gone. 48 pages and seven shots as before.
- The three Japanese noises (18, 33, 34) stayed, because `book-3/build/pages.py` explains them. Each sits by what makes it: DOSA at the robber's foot as he lands inside, GYU under the hand on the gun, JAKI beside the gun. No noise may be in a chapter without its line on the book's noises pages; `pages.py sfx1` names the ones that are missing.
- On page 33 the gun's grip is nearly black (`GripWood` in `flat`), so that the hand is seen to hold it against the striped wall.

## Print review (January 1, 2027)

Items 16 to 20 are in, on pages 23, 24, 28, 33 and 36 (book pages 202, 203, 207, 212 and 215). Every other page is the file it was.

- 23: Shrimp Detective says "This is just a visit with a friend.", so `justavisit()` is seen from Salandra's side, with him in front.
- 24: the laughing has the caption "Even later that evening." at the top.
- 28: "You're what keeps the rest of the city sane."
- 33: in `jargrab()` the gun is put into his fist by `shoot()`, as everywhere else, and only its barrel is in the jar. `dir` and `palm` of `W()` are in his own frame (out, forward, up), only `at` is a place in the room. The wall is darker in this panel, so that the hand and the gun stand out.
- 36: "Neigh." is lower, inside its own panel.
- Single pages go into the PDF with `../../book-3/build/swap_pages.py`. `scikit-image` and `OpenEXR` are needed for the render too.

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
- `twerk()` is the step of the Farty Boys, `towercart()` is chapter 17's tower on a cart, `martspag()` is the giant heap on the roof of the market. The sign stays free of noodles.
- His gun holds seven bullets and he does not reload here: one shot on 43, six on 44.
- He only ever fires bullets. The cookie is on the gun, never in it.
- "It" for the wind and for the cart, as in Ken's lines.
- Chief Eel's suit is called `ChiefSuit`, or it shares a material with Shrimp Detective's coat and turns that black.
- A line break in an `fx()` stops the lettering. Use two.
- `trim.FIRST['18']` is 181, after chapter 17's 40 pages. It moves with the chapters before it and must stay odd.
