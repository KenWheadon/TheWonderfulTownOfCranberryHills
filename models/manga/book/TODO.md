# Shrimp Detective, Volume 1: print book to-do

This is the hand-off for the collected print book (KDP paperback, 7 × 10 in). Everything Ken has decided so far is written down here, so another agent can pick it up cold. The chapter files in `models/manga/pages/` are not to be edited for the book. Book-only changes happen in the build (see "Build" below).

## Ken's decisions so far

- **Format:** KDP 7 × 10 in interior. Each page is a 2138 × 3075 PNG at 300 dpi with bleed. Safe area x 150–1988, y 150–2925.
- **The PDF must look exactly like the final Amazon upload.**
  - No "draft", "review copy" or "not for print" marks anywhere.
  - No captions or footers like "page X of chapter Y".
  - No cover pages inside the interior PDF. The cover is its own file.
  - Keep a printed page number only where the finished book has one. That's the small white box centred at the bottom, at (999,2879)–(1139,2925), with the number in Comic Neue Bold 34 at (1069,2902). Full-bleed art pages have no number.
- **Each chapter's "From the mind of" end page is dropped.** These are the last page of each folder listed in `DROP` in `build.py`.
- **The Cut's last story page (book p60, `pages/the-cut/29.png`) loses its end credit** ("From the mind of Ken Wheadon / The Wonderful Town of Cranberry Hills" and the motion capture line). Do this in the build only: fill the rectangle (300,2600)–(1840,2830) with (9,9,9). The BANG burst ends near y 2580. The motion capture credit moves to the copyright page.
- **Cut entirely:** the making-of pages, police sketch, art spreads 1 and 2, the "2 tiny comics" page, the Al Dente recipe page, the wanted poster.
- **Contents** sits on page 3. **Splash** (Shrimp walking down the street with the townsfolk) sits on page 4.
- **Case reports are split into 2 pages, both headed "CASE REPORTS".** Cases 1–3 go on the first bonus page after chapter 3. Cases 4–6 go in the back after all chapters.
- **Spaghetti tally** ("kill count") goes after chapter 6 (Second Opinion), before the Fresh Pasta bonus comic.
- **Every leftover bonus page becomes an ad page.**
- **No author's note** (Ken, Dec 29: the book already has the about-the-author page), and so no ad page at the back. **The sound effects guide** is the last facing spread (260–261), so readers can find it easily.
- **Line-up page** is kept and should be made as finished art.
- **Copyright:**
  - "© 2026 Ken Wheadon. All rights reserved."
  - The Wonderful Town of Cranberry Hills, Shrimp Detective and all characters, names and designs are Ken's trademarks.
  - No Creative Commons anywhere in the book. The repo licence is separate: see the root LICENSE.
- **Teaser** is built around chapters 7 and 8, Noise Complaint and Root Cause. Both chapter PDFs are now in `models/manga/`. Ken's hook: "What can he do when the one thing he's good at, shooting people that he thinks are committing crimes, is no longer an option?"
- **Repo changes:** push to the repo only when Ken okays it. Dec 29, Ken asked for the work to be picked up and finished; it is on the branch `shrimp-detective-volume-1-finish` (not merged, no PR). The cover refit to 262 pages is done there too.

## Ken's review notes, Dec 29 (all done on the branch)

- Melikoi off the page-4 splash: he gives the story away (`build/splash_fix.py`, `wel_nomel` in `build/book_panels.py`).
- Title page and copyright page redesigned (`build/pages1.py`).
- Margins: every word, balloon outline included, inside the safe area (150 px from every edge of the file). `page.py` now keeps the whole balloon inside; chapters 2–6 and Fresh Pasta were lettered again from `print-art/`. Chapter 1's inked panels at this version are not in the repo, so its four balloons that crossed the line were moved in the page files (`build/balloons_ch1.py`). The gingham back pages were pulled inside with `build/fitsafe.py`.
- Backgrounds: white, never black, except for memories. `bg='black'` became `'white'` in chapters 2–6 and Fresh Pasta; chapter 1 pages 01 and 10 were changed in the files (`build/gutters_ch1.py`). The rule is now rule 13 in `../PANEL-GUIDE.md`. Ken then asked for flashbacks to be dark wherever possible: Finger Food's "ten years ago" pages (book 83 and 84) have black page backgrounds; book 82 is one full-bleed picture, so it has no page background to change. Angel Hair's one-panel flashback (book 109) got a dark caption. Fresh Pasta is told as a memory from start to finish, so Ken asked for all of it dark: every page with a page background in `source/filmfp/panels.py` now has `bg='black'` (full-page splash pictures have none to change).
- Spaghetti tally: Shrimp shot three witnesses in Angel Hair; only Eye Witness himself got the empty clicks (`build/pages3.py`).
- No author's note, and no ad page at the back: 262 pages. Cover refit to 262 (spine 0.590 in, PASS).
- Ads: redone in Ken's Movies project (branch `claude/project-thread-pikwfb`, 11 ads) and merged here on Dec 29 at Ken's word.
- Every reference inside the book checked against the 262 pages (contents, the 20 sound effects, case reports, tally, residents, printed numbers). Two fixed with `build/refs.py`: the contents page now calls the sound guide by its printed title, HOW TO READ THE NOISES, and Melikoi's entry on page 253 says he is also in Fresh Pasta. The tally's numbers were all counted and are right.
- One light review PDF only (about 110 dpi). The 300 dpi print PDF only once Ken is happy.

## Page plan (262 pages)

| Page | What | Source | State |
|---|---|---|---|
| 1 | Title page | `pages/title.png` | redesigned Dec 29 (full-page picture, logo over it), for Ken's look |
| 2 | Copyright, credits and dedication | `pages/copyright.png` | police evidence log; dedication to Jessy-jean Kafka in its own box at the foot (Ken, Dec 29), for his look |
| 3 | Contents | `pages/contents.png` | done (bottom line updated, `build/pages3.py`) |
| 4 | Splash: Welcome to Cranberry Hills | `pages/splash.png` | done; Melikoi taken out Dec 29 (spoiler) |
| 5–30 | Ch 1 Al Dente | `pages/al-dente/` | chapter |
| 31–60 | Ch 2 The Cut | `pages/the-cut/` | chapter; p60 credit removed in build |
| 61–95 | Ch 3 Finger Food | `pages/finger-food/` | chapter |
| 96 | Case reports, cases 1–3 | `pages/case1.png` | done |
| 97–137 | Ch 4 Angel Hair | `pages/angel-hair/` | chapter |
| 138 | Ad: the classifieds | `pages/ad-138.png` | redone in Ken's Movies project, merged Dec 29 |
| 139–175 | Ch 5 Served Cold | `pages/served-cold/` | chapter |
| 176 | Ad: the morning classifieds | `pages/ad-176.png` | redone in Ken's Movies project, merged Dec 29 |
| 177–221 | Ch 6 Second Opinion | `pages/second-opinion/` | chapter |
| 222 | Spaghetti tally | `pages/tally.png` | done; the build repaints its number |
| 223–251 | Bonus: Fresh Pasta | `pages/fresh-pasta/` | chapter (no end page to drop, odd span is fine) |
| 252–253 | Residents of Cranberry Hills | `pages/res1.png`, `pages/res2.png` | done |
| 254–255 | The Line-up (spread) | `pages/lineup1.png`, `pages/lineup2.png` | done (`build/lineup.py`) |
| 256 | Case reports, cases 4–6 | `pages/case2.png` | done (retitled CASE REPORTS) |
| 257 | Teaser: next volume | `pages/teaser.png` | fixes done, for Ken's look |
| 258 | About the author | `pages/author.png` | done: Ken's photo and Squidward, Mortimer, Optimus and Hamantha (the stray); cropped photos in `photos/`, placed by `build/author_photos.py`. Ken okayed them for the public repo |
| 259 | Thank you / Case closed | `pages/thanks.png` | first draft |
| 260–261 | How to read the noises (sound effects guide) | `pages/sfx1.png`, `pages/sfx2.png` | done; page refs checked |
| 262 | Blank | | pure white, no number |

Chapter starts are odd pages: 5, 31, 61, 97, 139, 177, 223. The back runs 252–262. If the page count changes, check that this still holds.

## Page briefs (what each new page holds and how it is made)

The house style for bonus pages:
- Red gingham with a dot screen. Tile: `build/ging_tile.png`, 190 px period.
- Bangers titles in white with a black outline on a red offset blob.
- White boxes with thick black borders.
- Comic Neue Bold for body text.
- Black (9,9,9) and red (226,52,38) only, plus Melikoi's blue (24,98,222) where he appears.

Helpers are in `build/design.py`: `ging()`, `title()`, `box()`, `para()`, `art()`, `num()`, `stamp()`, `dots()`. The cut-out art is in `models/manga/cover/art/`.

### Splash, page 4: done

`pages/splash.png`. Shrimp walks toward camera down the street with Melikoi (blue), Salandra, the client, Dennis, the cyclops, the clown, Chief Eel and the pig man around him. The gingham "WELCOME TO CRANBERRY HILLS / PLEASE DO NOT STAND STILL." band is at the bottom. Staging is the `wel` shot in `build/book_panels.py`.

### The Line-up, pages 254–255: done

`pages/lineup1.png` and `pages/lineup2.png`, drawn by `build/lineup.py` from the inked shot in `print-art/book/` (`lineup.png` at 2x, mask `lineup_a.png`).
- Order, left to right: clown, client, Chief Eel, Dennis | Salandra, Melikoi (blue), cyclops, pig man, and the red fire hydrant from Served Cold, still in the hat, sweating. Plates 1–9 on the floor, height chart in feet, "THE LINE-UP" title, Shrimp's shadow as a dot screen over the middle.
- The figures are cut apart and re-spaced so nobody stands in the fold: four on the left page, four and the hydrant on the right.
- To render the shot again: append `build/book_panels.py` to `source/film6/panels.py` in a chapter 6 workspace, then `python comic.py lineup` and `BLUE=1 python ink.py lineup` (the `BLUE` switch is now in `source/film/ink.py`). Takes about 4 minutes plus inking.
- Poly Haven was out of reach when it was rendered (Dec 29), so the street textures, sky and props were stand-ins. Only the masked figures are used, so this does not show. The hydrant comes from `print-art/chapter-5/3c.png`.

### Title page, page 1: first draft

`pages/title.png`: Shrimp Detective / Everything Is a Crime / Volume 1 / By Ken Wheadon. It uses `cover/art/spine-shrimp.png`. A gingham strip at the bottom holds an "EVIDENCE: this copy was handled by ____" tag, so Ken can sign copies at conventions. No page number. Drawn by `build/pages1.py`.

### Copyright and credits, page 2: first draft

`pages/copyright.png` holds:
- Title, "Volume 1. First edition."
- © line, trademark line, and "no copying without written permission except short quotes in a review".
- The fiction line: "Any resemblance to real shrimp is a crime."
- The motion capture credit: "Motion capture data from mocap.cs.cmu.edu, created with funding from NSF EIA-0196217." This is required, see `models/CREDITS.md`.
- MakeHuman (CC0), Poly Haven (CC0), fonts (SIL Open Font License), and a brand-names line.
- The stool art, captioned "The stool was innocent."

No ISBN: KDP assigns one. Add it if Ken buys his own. Drawn by `build/pages1.py`.

### Case reports: done

- `pages/case1.png` (page 96) and `pages/case2.png` (page 256) both say CASE REPORTS. `build/pages3.py` copied the head of case1 over case2. The build paints the page numbers.

### Teaser, page 258: first draft, needs fixes

`pages/teaser.png` is a black dot-screen page. It reads:
1. NEXT TIME IN CRANBERRY HILLS
2. "Four hundred noise complaints. / Six shots. Reload. There are always more in the pocket. / Until there aren't."
3. Shrimp aiming `cover/art/shrimp.png`, with an empty-gun click (カチッ / "click").
4. "What does a detective do when he can't shoot the problem?"
5. SHRIMP DETECTIVE WILL RETURN. / Volume 2: Noise Complaint and Root Cause

Fixed (Dec 29): the Shrimp art is shrunk to fit between the top lines and the box, and the "Volume 2" line sits clear of the page-number box.

Drawn by `build/pages2.py`.

### About the author, page 258: done

Ken's photo and his four cats, named: Squidward and Mortimer (hairless), Optimus (the Maine Coon), Hamantha (the stray). `build/author_photos.py` places the cropped photos from `photos/` on the page.

### Thank you, page 260: first draft

`pages/thanks.png`: "CASE CLOSED." and "Thank you for reading." It explains that every case began as a free animated film. It has a QR code to the films' YouTube playlist (https://youtube.com/playlist?list=PLNmQumVO6xuE) and two spaghetti plates. Drawn by `build/pages2.py`, which needs `pip install qrcode`.

### Author's note, page 261: first draft

`pages/note.png`: gingham with a white box. The text is from the plan doc, signed "Ken" in red, with the hydrant art. Drawn by `build/pages2.py`.

### Ads, pages 138, 176 and 257: done, for Ken's look

`ads/ads.py PAGE` draws each page into `pages/ad-PAGE.png`, with the copy from `ads/README.md`. The page number decides the layout, so a page can move or a fourth can be added in `LAYOUT`. 138: the classifieds. 176: a magazine back page with coupons. 257: posters on a brick wall. All the copy is draft for Ken to cut or change.

### Contents bottom line: done

`build/pages3.py` repainted it. The bottom line reads "FRESH PASTA: PAGE 223. RESIDENTS AND MORE: PAGE 252. HOW TO READ THE NOISES: PAGE 260". The six chapter page numbers on it are already right. Repaint the bottom strip (x 162–1976, y 2710–2774) white and redraw the line in Comic Neue Bold 38, centred at (1069, 2742).

## Build

    python models/manga/book/build/build.py . OUT.pdf 300 92     # print quality
    python models/manga/book/build/build.py . OUT.pdf 110 72     # light review copy for a phone (the only review copy)

`build/build.py` makes the interior PDF from the chapter folders plus `pages/*.png`, following the page plan above. It checks the plan (262 pages, every chapter start and back page in its place) before it writes anything, and writes `build/log.json` with the page map. Reworked Dec 29:
- No label strip, no cover pages, no draft marks. PDF title "Shrimp Detective".
- `renum.renum` repaints every chapter page's number to its place. Full-bleed art pages (`busy`) and pages with no number (`none`) are left alone: 82 and 11 of them; the 11 were checked by eye.
- The Cut p60 credit is filled black. Back-matter pages get their number box. Page 262 is pure white.
- The PDF holds JPEGs at the DPI given. For the KDP upload use 300 dpi; a lossless upload would need PNG images instead.

The chapter files themselves should get the same page-number fix before the final upload, but only after Ken okays it.

`build/patch.py` and `build/draft.py` were used once to turn the old draft PDFs into `pages/*.png`. They aren't needed again, since the PNGs are here. `build/draft.json` is no longer read.

## Cover

Refit to 262 pages on Dec 29 (`python cover.py 262` in `models/manga/cover/`): spine 0.590 in, full wrap 14.840 × 10.25 in, KDP check PASS. If the count changes again, run it again with the new number. The spaghetti car is off the back at Ken's word (Dec 29); the barcode corner is plain red.

## Still open

- **Ken's look** at the redesigned title and copyright pages, the teaser, thank you and the line-up.
- The chapter PNGs' own page numbers, once Ken okays changing them.
