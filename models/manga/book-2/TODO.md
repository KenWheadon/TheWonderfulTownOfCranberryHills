# Shrimp Detective, Volume 2: print book to-do

The second collected book (KDP paperback, 7 x 10 in), in the shape of [Volume 1](../book/TODO.md). Started December 29, 2026. Read Volume 1's TODO.md for Ken's rules; they all hold here. The files in `../pages/` and `../book/` are not edited for this book.

## Where it stands

- Six chapters planned, 7 to 12, then a bonus comic. **7, Noise Complaint, and 8, Root Cause, are in.**
- 9 is getting final tweaks elsewhere. 10, 11 and 12 are being made elsewhere, 11 and 12 on their own branches. (Ken, December 29)
- Chapters 11 (Joy Ride) and 12 (Bench Warrant) carry on as comics without a film first. From the next story on: storyboard, then film, then graphic novel. (Ken, December 29)
- The bonus comic, **Farty Boys**, is in (December 29): 31 pages. Its last page is only the credit, so it is left out.
- A first cover wrap is in `cover/`, for the planned 294 pages. No 300 dpi render of the inside. One light review PDF only.

## Page plan: 294 pages for now

`python build/plan.py` prints it. The lengths of 9 and 10 are assumed: the chapter in the same place in Volume 1.

| Page | What | State |
|---|---|---|
| 1 | Title: Shrimp Detective slurps a noodle (Ken, December 29) | draft; "There's been a complaint." is a draft subtitle |
| 2 | Copyright and credits, as a noise complaint form | draft; spot held for Ken's dedication; check the year before print |
| 3 | Contents | fills itself from `plan.py` |
| 4 | Splash: Welcome back to Cranberry Hills | draft |
| 5-48 | Ch 7 Noise Complaint, 44 pages | in |
| 49-90 | Ch 8 Root Cause, 42 pages | in |
| 91-125 | Ch 9 | open slot, 35 assumed |
| 126 | Case reports 7, 8, 9 | 9 is a marked gap |
| 127-167 | Ch 10 | open slot, 41 assumed |
| 168 | Classifieds, evening edition | draft |
| 169-213 | Ch 11 Joy Ride, 45 pages | script and roughs approved; final pages wait for Ken's word |
| 214 | Classifieds, weekend edition | draft |
| 215-251 | Ch 12 Bench Warrant, 37 pages | script and roughs approved; final pages wait for Ken's word |
| 252 | Spaghetti tally | counted for 7 and 8, gaps for the rest |
| 253-283 | Bonus: Farty Boys, 31 pages | in |
| 284-285 | Noisy residents of Cranberry Hills | one gap |
| 286-287 | The line-up | draft, people from 7 and 8 |
| 288 | Case reports 10, 11, 12 | three marked gaps |
| 289 | Teaser | gap for Volume 3's hook |
| 290 | About the author | Volume 1's page, used as it is |
| 291 | Thank you | draft |
| 292-293 | How loud is that noise? (sound guide) | page numbers read from the chapters' lettering |
| 294 | Blank | |

## Adding a chapter

1. Merge its pages (`../pages/NAME/`, `00.png` is the cover), its `../source/filmN/` and `../print-art/chapter-N/` into this branch.
2. In `build/plan.py` set `dir`, `title` and `src` of its line. The length is counted from the folder. If its last page is only the "From the mind of" credit, add NAME to `DROP_END`.
3. If a balloon crosses the safe line, or the last story page carries the credit, add the pages to `build/letter.py` and run it. White page backgrounds; dark only for flashbacks.
4. In `build/pages.py`: its case report (`CASES`), its tally rows, its residents, its picture on the contents (`art_`), and noises worth a line.
5. `python build/pages.py && python build/build.py OUT.pdf 110 72`. `plan.py` puts every chapter on a right-hand page. If a chapter's length is even, the page after it may not fit: it says so, and leaves a blank or drops an ad.

## What was changed in chapters 7 and 8 for the book

In `chapters/`, made by `build/letter.py`; the chapter files themselves are untouched.
- 23 pages lettered again: balloons that crossed the safe line are moved in, now the whole balloon and not only its words. Book pages 13, 29, 39, 40, 41, 43, 47, 48 and 51, 52, 53, 56, 61, 67, 69, 73, 75, 80, 82, 83, 84, 88, 90.
- The "From the mind of" credits on pages 48 and 90 are gone; they are on the copyright page. "To be continued" stays on 48.
- Page 83, "Literally one chapter ago.", is a flashback in one panel: its caption is dark, like "Literally two days ago." in Volume 1.
- All page backgrounds in both chapters were white already. No other flashbacks.

In Farty Boys, pages 254, 255, 256 and 283 are lettered again for the same reason: whole balloons inside the safe line.

## Files

- `build/plan.py` what is on which page. `build/pages.py` the pages around the chapters. `build/lineup.py` the line-up. `build/letter.py` chapter pages for the book. `build/build.py` the PDF. `build/log.json` the last page map.
- `ads/ads.py` the classifieds, `ads/jobs.py` where each picture comes from, `ads/art/` the pictures.
- `print-art/` the inked pictures made for this book: `title2`, `wel2` (splash), `lineup2`.
- Needs `pillow numpy opencv-python-headless reportlab qrcode`, and `bpy==5.3.1 scipy scikit-image OpenEXR` to render.

## The cover wrap

`python cover/cover.py` (needs `pikepdf` too) writes the KDP wrap and its preview: back, spine and front, 600 dpi, CMYK. It takes the page count from `build/plan.py`, sets the spine by it and checks KDP's rules, so run it again when a chapter comes in. The words are in `TEXT`. Ken asked (December 29) for Shrimp Detective slurping a noodle, with the bongo player and the mime behind him. Black with red lines, where Volume 1 is red with black lines. The figures in `cover/art/` are the panels `cv_s`, `cv_b` and `cv_q` of `build/book_panels.py`, inked and saved with their `_a.png` as transparency. The back is a complaint form about him; its words are a draft.

## Render the new pictures

1. `python models/tools/setup_film.py noise-complaint --to ~/w`. If Poly Haven is out of reach, `build/standins.py` makes plain stand-ins; that is what these pictures used.
2. Move `film/` to `film7/` and `vo/` to `c7/vo/`, copy `../source/film/` to `film/` and `../source/fonts/` to `fonts/`, lay `../source/film7/` over `film7/`, link the shared scripts from `film/` into `film7/` (see `../source/film/COMIC-README.md`), and copy `hunt.py` and `roots.py` from `models/films/root-cause/film/` into it.
3. Append `build/book_panels.py` to `film7/panels.py`, then `python film7/comic.py title2` and `python film7/ink.py title2` (the same for `wel2` and `lineup2`, one at a time: `lineup2` changes who the letter k is).
4. Ads: `python models/tools/setup_film.py FILM --to WS/FILM`, then `AD_WS=WS AD_OUT=OUT python ads/shoot.py NAME` and `AD_OUT=OUT python ads/ink_ad.py NAME`. For the library and the oyster bar the workspace is `WS/noise-complaint` with its `film/` renamed `film_orig/`.

## The ads

| Page | Business | Picture from |
|---|---|---|
| 168 | The Grand Hotel | Mood Lighting S19 |
| 168 | Business Meh | Business Meh S02 |
| 168 | The Corner Store | Duty Free S36 |
| 168 | Pocketmax | Portable S03 |
| 168 | Happy Cluck | The Nugget Who Knew Too Much S01 |
| 214 | The Bakery | Job Security S01 |
| 214 | Public Library | Noise Complaint S12 |
| 214 | Ghost Toasters | Ghost Toasters S05 |
| 214 | Oyster Bar | the street of Noise Complaint |
| 214 | Fire Department | Job Security S02 |

None of Volume 1's ads is used again, and nothing gives away a chapter.

## For Ken

- The dedication on page 2, if he wants one.
- All the new jokes are drafts: title line, complaint form, splash, case reports, tally, residents, line-up, ads, teaser, thank you, noises.
- Volume 3's hook on page 289, once 9 to 12 are settled.
