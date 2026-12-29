# Shrimp Detective, Volume 2: print book to-do

The second collected book (KDP paperback, 7 x 10 in), in the shape of [Volume 1](../book/TODO.md). Started December 29, 2026. Read Volume 1's TODO.md for Ken's rules; they all hold here. The files in `../pages/` and `../book/` are not edited for this book.

## Where it stands

- Six chapters planned, 7 to 12, then a bonus comic. **7, Noise Complaint, and 8, Root Cause, are in.**
- **9, Market Price, 11, Joy Ride, and 12, Bench Warrant, are in, in their approved rough pages** (Ken asked for them, December 29). `build/rough.py` takes them out of the rough PDFs. The finished 300 dpi pages wait for Ken's word and replace the rough ones by themselves once they are in `../pages/market-price/`, `../pages/joy-ride/` and `../pages/bench-warrant/`.
- **10, Crime of Fashion, is in, in its approved rough pages** (Ken approved it and asked for it here, December 29). Every chapter is in now. He also asked for its people on the extra pages: the man in the barrel, the bait in the tie, the Fashion Police.
- Chapters 11 (Joy Ride) and 12 (Bench Warrant) carry on as comics without a film first. From the next story on: storyboard, then film, then graphic novel. (Ken, December 29)
- The bonus comic, **Farty Boys**, is in (December 29): 31 pages. Its last page is only the credit, so it is left out.
- A first cover wrap is in `cover/`, for the planned 298 pages. No 300 dpi render of the inside. One light review PDF only.

## Page plan: 298 pages

`python build/plan.py` prints it. No length is assumed any more.

| Page | What | State |
|---|---|---|
| 1 | Title: Shrimp Detective slurps a noodle (Ken, December 29) | draft; "There's been a complaint." is a draft subtitle |
| 2 | Copyright and credits, as a noise complaint form | draft; Ken's dedication to his development team is in, in his words (December 29); check the year before print |
| 3 | Contents | fills itself from `plan.py` |
| 4 | Splash: Welcome back to Cranberry Hills | draft; now with the man in the barrel, the man in the tie and the Fashion Police (Ken, December 29) |
| 5-48 | Ch 7 Noise Complaint, 44 pages | in |
| 49-90 | Ch 8 Root Cause, 42 pages | in |
| 91-126 | Ch 9 Market Price, 36 pages | in, rough pages |
| 127 | Case reports 7, 8, 9 | draft |
| 128 | They looked loud: the four from chapter 7, on the line-up's wall | draft; Ken asked for them on the blank page (December 29). Drawn by `build/lineup.py` |
| 129-169 | Ch 10 Crime of Fashion, 41 pages | in, rough pages |
| 170 | Classifieds, evening edition | draft |
| 171-215 | Ch 11 Joy Ride, 45 pages | in, rough pages |
| 216 | Classifieds, weekend edition | draft |
| 217-253 | Ch 12 Bench Warrant, 37 pages | in, rough pages |
| 254 | Spaghetti tally | counted, chapters 7 to 12: 20 and all the criminals |
| 255-285 | Bonus: Farty Boys, 31 pages | in |
| 286-287 | Noisy residents of Cranberry Hills | full; Salandra took the last place |
| 288 | Fashion victims: six people from chapter 10 | draft, new |
| 289 | Case reports 10, 11, 12 | draft |
| 290-291 | The line-up | draft; the barrel is number 5, the tie number 8, and the Fashion Police watch from behind glass. The quiet man and the elbows made room; both are still on page 286 |
| 292 | Teaser | draft, from Ken's idea for Volume 3: he gets to the bottom of Cranberry Hills, why the residents are the way they are (December 29) |
| 293 | About the author | Volume 1's page, used as it is |
| 294-295 | How loud is that noise? (sound guide) | page numbers read from the chapters' lettering; two noises from chapter 10 |
| 296 | Personals | draft |
| 297 | Thank you | draft; the last page was blank before. It says "some of the cases" started as films, because 10, 11 and 12 did not |
| 298 | Blank | the last page |

## Adding a chapter

1. Merge its pages (`../pages/NAME/`, `00.png` is the cover), its `../source/filmN/` and `../print-art/chapter-N/` into this branch.
2. In `build/plan.py` set `dir`, `title` and `src` of its line. The length is counted from the folder. If its last page is only the "From the mind of" credit, add NAME to `DROP_END`.
3. **Take the end notes out** (Ken, December 29): "From the mind of Ken Wheadon, The Wonderful Town of Cranberry Hills" and the motion capture credit. Page 2 of the book has them once, for everything. The rule is in [../PANEL-GUIDE.md](../PANEL-GUIDE.md).
4. If a balloon crosses the safe line, or the last story page carries the credit, add the pages to `build/letter.py` and run it. White page backgrounds; dark only for flashbacks.
5. In `build/pages.py`: its case report (`CASES`), its tally rows, its residents, its picture on the contents (`art_`), and noises worth a line.
6. `python build/pages.py && python build/build.py OUT.pdf 110 72`. `plan.py` puts every chapter on a right-hand page. If a chapter's length is even, the page after it may not fit: it says so, and leaves a blank or drops an ad.

## What was changed in chapters 7 and 8 for the book

In `chapters/`, made by `build/letter.py`; the chapter files themselves are untouched.
- 23 pages lettered again: balloons that crossed the safe line are moved in, now the whole balloon and not only its words. Book pages 13, 29, 39, 40, 41, 43, 47, 48 and 51, 52, 53, 56, 61, 67, 69, 73, 75, 80, 82, 83, 84, 88, 90.
- The "From the mind of" credits on pages 48 and 90 are gone; they are on the copyright page. "To be continued" stays on 48.
- Page 83, "Literally one chapter ago.", is a flashback in one panel: its caption is dark, like "Literally two days ago." in Volume 1.
- All page backgrounds in both chapters were white already. No other flashbacks.

In Farty Boys, pages 256, 257, 258 and 285 are lettered again for the same reason: whole balloons inside the safe line.

Chapter 9's last page (126) has lost its end note too: `rough-fix/market-price/35.png` replaces the rough page. When the finished art of chapter 9 is here, run `build/letter.py 9`; a small stray curve on his coat, low in the middle, comes out from under the note and can be painted white. Chapter 10's last page (169) is without its note in `rough-fix/crime-of-fashion/40.png`. Chapters 11 and 12 have no end note.

Chapters 9 to 12 come from their rough PDFs, so they are not lettered again yet. In chapter 10 some of the Japanese sound effects on full pages stand a little over the safe line; the words are inside. Check the safe line when their finished pages arrive: add them to `build/letter.py` if needed. Their pictures on the contents, case reports and residents are cut from rough pages (`page:` in `build/pages.py`); change them to inked pictures then.

## Files

- `build/plan.py` what is on which page. `build/rough.py` approved rough pages, until the finished ones are here (they go in `rough/`, not in git). `build/pages.py` the pages around the chapters. `build/lineup.py` the line-up. `build/letter.py` chapter pages for the book. `build/build.py` the PDF. `build/log.json` the last page map.
- `ads/ads.py` the classifieds, `ads/jobs.py` where each picture comes from, `ads/art/` the pictures.
- `print-art/` the inked pictures made for this book: `title2`, `lineup2` (`build/book_panels.py`), `wel3` (splash), `lineup3`, `window3` (`build/book_panels10.py`). `wel2` is the first splash, not used now.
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
| 170 | The Grand Hotel | Mood Lighting S19 |
| 170 | Business Meh | Business Meh S02 |
| 170 | The Corner Store | Duty Free S36 |
| 170 | Pocketmax | Portable S03 |
| 170 | Happy Cluck | The Nugget Who Knew Too Much S01 |
| 216 | The Bakery | Job Security S01 |
| 216 | Public Library | Noise Complaint S12 |
| 216 | Ghost Toasters | Ghost Toasters S05 |
| 216 | Oyster Bar | the street of Noise Complaint |
| 216 | Fire Department | Job Security S02 |

None of Volume 1's ads is used again, and nothing gives away a chapter.

## For Ken

- All the new jokes are drafts: title line, complaint form, splash, case reports, tally, residents, line-up, ads, teaser, thank you, noises.
- The words of the teaser on page 292.
