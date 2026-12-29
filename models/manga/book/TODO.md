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
- **Author's note** is the third-last page. **The sound effects guide** is the last facing spread, so readers can find it easily.
- **Line-up page** is kept and should be made as finished art.
- **Copyright:**
  - "© 2026 Ken Wheadon. All rights reserved."
  - The Wonderful Town of Cranberry Hills, Shrimp Detective and all characters, names and designs are Ken's trademarks.
  - No Creative Commons anywhere in the book. The repo licence is separate: see the root LICENSE.
- **Teaser** is built around chapters 7 and 8, Noise Complaint and Root Cause. Both chapter PDFs are now in `models/manga/`. Ken's hook: "What can he do when the one thing he's good at, shooting people that he thinks are committing crimes, is no longer an option?"
- **Repo changes:** push to the repo only when Ken okays it. The cover refit waits for Ken's yes.

## Page plan (264 pages)

| Page | What | Source | State |
|---|---|---|---|
| 1 | Title page | `pages/title.png` | first draft, needs Ken's look |
| 2 | Copyright and credits | `pages/copyright.png` | first draft, needs Ken's look |
| 3 | Contents | `pages/contents.png` | done, bottom line needs updating (see below) |
| 4 | Splash: Welcome to Cranberry Hills | `pages/splash.png` | done (new street art) |
| 5–30 | Ch 1 Al Dente | `pages/al-dente/` | chapter |
| 31–60 | Ch 2 The Cut | `pages/the-cut/` | chapter; p60 credit removed in build |
| 61–95 | Ch 3 Finger Food | `pages/finger-food/` | chapter |
| 96 | Case reports, cases 1–3 | `pages/case1.png` | done |
| 97–137 | Ch 4 Angel Hair | `pages/angel-hair/` | chapter |
| 138 | Ad | see `ads/` | to do |
| 139–175 | Ch 5 Served Cold | `pages/served-cold/` | chapter |
| 176 | Ad | see `ads/` | to do |
| 177–221 | Ch 6 Second Opinion | `pages/second-opinion/` | chapter |
| 222 | Spaghetti tally | `pages/tally.png` | done; repaint its page number to 222 |
| 223–251 | Bonus: Fresh Pasta | `pages/fresh-pasta/` | chapter (no end page to drop, odd span is fine) |
| 252–253 | Residents of Cranberry Hills | `pages/res1.png`, `pages/res2.png` | done |
| 254–255 | The Line-up (spread) | not made yet | to do |
| 256 | Case reports, cases 4–6 | `pages/case2.png` | retitle needed (see below) |
| 257 | Ad | see `ads/` | to do |
| 258 | Teaser: next volume | `pages/teaser.png` | first draft, needs fixes |
| 259 | About the author | `pages/author.png` | needs Ken's two photos |
| 260 | Thank you / Case closed | `pages/thanks.png` | first draft |
| 261 | Author's note | `pages/note.png` | first draft |
| 262–263 | How to read the sounds (sound effects guide) | `pages/sfx1.png`, `pages/sfx2.png` | done; page refs checked |
| 264 | Blank | | pure white, no number |

Chapter starts are odd pages: 5, 31, 61, 97, 139, 177, 223. If the page count changes, check that this still holds.

## Pages still to do, with briefs

The house style for bonus pages:
- Red gingham with a dot screen. Tile: `build/ging_tile.png`, 190 px period.
- Bangers titles in white with a black outline on a red offset blob.
- White boxes with thick black borders.
- Comic Neue Bold for body text.
- Black (9,9,9) and red (226,52,38) only, plus Melikoi's blue (24,98,222) where he appears.

Helpers are in `build/design.py`: `ging()`, `title()`, `box()`, `para()`, `art()`, `num()`, `stamp()`, `dots()`. The cut-out art is in `models/manga/cover/art/`.

### Splash, page 4: done

`pages/splash.png`. Shrimp walks toward camera down the street with Melikoi (blue), Salandra, the client, Dennis, the cyclops, the clown, Chief Eel and the pig man around him. The gingham "WELCOME TO CRANBERRY HILLS / PLEASE DO NOT STAND STILL." band is at the bottom. Staging is the `wel` shot in `build/book_panels.py`.

### The Line-up, pages 254–255: to do

A police line-up spread.
- **Order, left to right:** clown, client, Chief Eel, Dennis, Salandra, Melikoi (blue), cyclops, pig man, and a fire hydrant at the end.
- All face camera against a height-chart wall.
- Add a "THE LINE-UP" Bangers title and number plates 1–9.
- Draw sweat drops on the hydrant.
- Lay Shrimp's huge shadow over everyone. Use the silhouette from `cover/art/shrimp.png` alpha as a dark dot screen.
- Page-number boxes 254 and 255. Split into two PNGs (`lineup1.png`, `lineup2.png`).

The staging is the `lineup` shot in `build/book_panels.py`.
- Shot settings: 4276 × 2600, `ground='white'`, and `fgx=('fire_hydrant',)` so `ink.py` writes `lineup_a.png`, an alpha mask of the figures.
- A quarter-size rough checked out: everyone faces camera and the mask works. The full-size render was stopped before it finished.

To render:
1. Append `build/book_panels.py` to `source/film6/panels.py` in a working copy.
2. Run `SC=1 python comic.py lineup`, then `SC=1 BLUE=1 python ink.py lineup`.
   - `ink.py` needs one change for Melikoi's blue outside chapters 5 and fp: `BL=BOOK in('5','fp') or bool(os.environ.get('BLUE'))`.
3. Draw the height chart, title, plates, sweat and shadow in PIL, behind and over the masked figures.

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

### Case reports: cases 1–3 done, cases 4–6 need a retitle

- `pages/case1.png` (page 96) already says CASE REPORTS.
- `pages/case2.png` (page 256) is still titled "ALL SOLVED". Cover that title and redraw it as "CASE REPORTS" in the same style. Its page-number box should read 256.

### Teaser, page 258: first draft, needs fixes

`pages/teaser.png` is a black dot-screen page. It reads:
1. NEXT TIME IN CRANBERRY HILLS
2. "Four hundred noise complaints. / Six shots. Reload. There are always more in the pocket. / Until there aren't."
3. Shrimp aiming `cover/art/shrimp.png`, with an empty-gun click (カチッ / "click").
4. "What does a detective do when he can't shoot the problem?"
5. SHRIMP DETECTIVE WILL RETURN. / Volume 2: Noise Complaint and Root Cause

Fixes needed:
- The Shrimp art is too tall and covers the top lines. Shrink it, or move the text into a box.
- The page-number box sits on top of the "Volume 2" line. Move that line up.

Drawn by `build/pages2.py`.

### About the author, page 259: needs Ken's photos

`pages/author.png` still has the "PHOTO OF KEN GOES HERE" and "CAT PHOTO" boxes. Ken has to supply both photos.

### Thank you, page 260: first draft

`pages/thanks.png`: "CASE CLOSED." and "Thank you for reading." It explains that every case began as a free animated film. It has a QR code to the films' YouTube playlist (https://youtube.com/playlist?list=PLNmQumVO6xuE) and two spaghetti plates. Drawn by `build/pages2.py`, which needs `pip install qrcode`.

### Author's note, page 261: first draft

`pages/note.png`: gingham with a white box. The text is from the plan doc, signed "Ken" in red, with the hydrant art. Drawn by `build/pages2.py`.

### Ads, pages 138, 176 and 257: to do

These have their own work-in-progress folder at [`ads/`](ads/), with its own README. Finish the three ad pages there, then drop them into the build at 138, 176 and 257. Each ad page keeps a page-number box.

### Contents bottom line

`pages/contents.png` needs its bottom line to read "FRESH PASTA: PAGE 223. RESIDENTS AND MORE: PAGE 252. HOW TO READ THE SOUNDS: PAGE 262". The six chapter page numbers on it are already right. Repaint the bottom strip (x 162–1976, y 2710–2774) white and redraw the line in Comic Neue Bold 38, centred at (1069, 2742).

## Build

`build/build.py REPO OUT.pdf build/draft.json DPI QUALITY` makes the interior PDF from the chapter folders plus `pages/*.png`. It writes `build/log.json` with the page map.

**It still needs rework to match the plan above:**
- Turn off the label strip (`STRIP`) and its "Page n · …" and "review copy" text.
- Remove the Cover A and Cover B pages and the "DRAFT LAYOUT" label in `draft()`.
- Set the PDF title to "Shrimp Detective".
- Replace the old `BACK` list and fillers with the 264-page plan: case1 after Finger Food, ads after Angel Hair and Served Cold, tally after Second Opinion, then the back matter in table order.
- Call `renum.renum(im, n)` on every chapter page. Chapter PNGs from The Cut onward print numbers 2 higher than their new place, left over from 2 Al Dente pages being removed earlier. For example, `second-opinion/10.png` prints 189 but sits on p187. `renum` finds the number box and repaints it. It returns 'busy' for full-bleed art and leaves those pages alone. It was checked on every chapter page.
- Apply The Cut p60 credit fill (see Decisions).
- Make page 264 pure white.

The chapter files themselves should get the same page-number fix before the final upload, but only after Ken okays it.

`build/patch.py` and `build/draft.py` were used once to turn the old draft PDFs into `pages/*.png`. They aren't needed again, since the PNGs are here.

## Cover

The pushed cover (`models/manga/cover/`, commit 7cd08ec) is sized for 246 pages. The spine is pages × 0.002252 in.
- At 264 pages the spine is 0.5945 in and the full wrap is about 14.845 × 10.25 in (`python cover.py 264`).
- Refit only once the final page count is settled and Ken says yes.
