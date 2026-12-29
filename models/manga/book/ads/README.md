# Cranberry Hills ad pages (Shrimp Detective print book)

Two pages of the town's own newspaper, THE CRANBERRY HILLS CLASSIFIEDS, for the collected edition: **138** (after Angel Hair) and **176** (after Served Cold). The third page, in the back of the book, was dropped.

Status: redone, with Ken's notes on the words, waiting for Ken's look. The words are draft for Ken to cut or change.

## What Ken asked for

- Illustrated newspaper classifieds, never text only.
- Every ad is clearly for one single business. No mixing of two ideas.
- The words sell the store and are built on what is odd about that store. They are not lines quoted from the episode, and never another character's joke. ("You can see everything" was Eye Witness's joke, so Tony's now offers free spit; the bank's currency is burgers.)
- No manga panels that do not fit the ad. The pictures come from the finished shorts, or are made new.
- A page shows only things from the chapters before it, so nothing is given away.

## The ads

| Page | Business | Picture from | Shot |
|---|---|---|---|
| 138 | Tony's Pizza | I Saw That | S07 |
| 138 | Rug Exchange | Rug Pull | S01 |
| 138 | Dennis, Attorney at Law (in Angel Hair) | Rug Court | S16 |
| 138 | Mega Mart Returns | Return Window | S02 |
| 138 | Suds & Duds, the laundromat | Loose Change | S02 |
| 138 | Sole Mates Shoes | Tandem | S18 |
| 176 | Gary's Snacks, a vending machine | Duck Machine | S04, S08 |
| 176 | Melikoi, also a detective (Served Cold) | Served Cold | S19 |
| 176 | First National Bank | Shell Company | S06, with the burgers of S07 |
| 176 | Omakase Sushi Bar | Omakase | S09 |
| 176 | Doreen's Diner | Lunch Ends at Two | S14 |

Melikoi, from chapter 5, is only on 176. Nothing on either page comes from a later chapter.

## Make a picture or a page again

`art/` holds the finished pictures at twice their size in the book. They are new pictures of the shorts' own scenes, with other customers and props left out and the camera set for the ad.

1. `python models/tools/setup_film.py return-window --to WS/return-window` for the short you need (the workspaces go in one folder, `WS`). Needs `bpy==5.3.1 numpy pillow scipy scikit-image opencv-python-headless OpenEXR`.
2. `AD_WS=WS AD_OUT=OUT python shoot.py mart prev` for a quick colour test, without `prev` for the real passes. `jobs.py` holds the shot, moment and camera of each picture.
3. `AD_OUT=OUT python ink_ad.py mart` inks it in black, white and red. Signs that must stay readable are listed in `SIGN`.
4. Copy the PNG to `art/` and run `python ads.py 138` or `176`.

## Print setup (from `source/film/trim.py`, `printbook.py`, `page.py`)

- 7 x 10 in trim, KDP paperback, 300 dpi. File is **2138 x 3075 px** (7.125 x 10.25 in).
- Bleed (0.125 in = 37.5 px) on top, bottom and the **outside** edge only, never the spine side. Left (even) page: bleed on the left. Right (odd) page: bleed on the right. `trim.cut(n)` gives the trimmed box.
- Keep lettering and page numbers 150 px in from every file edge (`trim.SAFE`). Thinnest line 3 px (0.75 pt).
- Page number: centred at `trim.NUM` = (PW/2, PH-169), Comic Neue Bold 34 px, ink. `bonus.py` shows how.
- Colours are exact: ink (9,9,9), paper (255,255,255), red spot (226,52,38). `printbook.py` quantises every page to those three and the blends between them, so draw only with them (greys = ink/paper mixes or halftone). Blue (24,98,222) belongs to Melikoi only (chapter 5); `printbook.py` would flatten it, so leave it out or ask Ken.
- Draw at 2x (`S=2`) and downscale with LANCZOS, like `page.py`.
- Save PNG with `dpi=(300,300)`, then bind with `img2pdf` at `trim.FILE_IN`.
