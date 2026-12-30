# Hand-off: Shrimp Detective, Volume 2

Written December 29, 2026, for whoever picks the book up next. Branch: `shrimp-detective-volume-2`. No pull request, nothing merged to main. **Newest state, with chapter 10 and main merged in: branch `claude/project-thread-1gn8sx`**, which carries straight on from it. `TODO.md` beside this file has the full page plan, the changes made to chapters 7 and 8, the ads table and the render steps; this is the short version.

## Done

- The branch holds main as of `11cee40` with Volume 1's book build merged in, and everything for this book in `models/manga/book-2/`. Main has since gained a wiki update (`6f9d7a1`), not merged here; it touches no manga.
- A plan for six chapters (7 to 12) and a bonus comic: 298 pages, the last one blank, in `build/plan.py`.
- Chapters 7, Noise Complaint (book pages 5-48), and 8, Root Cause (49-90), are in. 23 of their pages are lettered again in `chapters/` so whole balloons stay inside KDP's safe area. The originals in `../pages/` are untouched.
- Drawn new for this book: title, copyright form, contents, splash, two case report pages, two classified ad pages with ten pictures, spaghetti tally, two residents pages, the line-up spread, teaser, thank you, two pages on noises. The author page is Volume 1's, used as it is.
- Chapters 9 to 12 (91-126, 129-169, 171-215, 217-253) are in, finished at 300 dpi, from `../pages/`. Their inked pictures are in `../print-art/`.
- The people of chapter 10 are on the extra pages: splash, line-up, a third residents page (288), tally, case report, sound guide. New pictures: `build/book_panels10.py`.
- No slot is open any more. The review PDF was looked through as small page images. The PDF is not in the repository; the command below makes it in seconds.

## Half done

- Nothing in the drawing. Every page is at print size and no words stand in the bleed area (December 30).
- Ken has the first review copy (December 29). His notes so far: page 1 is him slurping a noodle, and a cover wrap with the bongo player and the mime. Both done. Every new joke is a draft.

## Run it again

    pip install pillow numpy opencv-python-headless reportlab qrcode pikepdf
    cd models/manga/book-2
    python build/plan.py                          # the page plan, and what is missing
    python build/pages.py                         # draws the pages round the chapters (or name some: title contents)
    python build/lineup.py                        # the line-up spread
    python build/letter.py                        # chapter pages lettered for the book
    python ads/ads.py                             # the classifieds
    python build/build.py review.pdf 78 34        # the light review copy, under 20 MB for a phone
    python build/build.py print.pdf 300 88        # the print file for KDP, about 490 MB
    python build/edges.py FONT.otf                # words in the pictures that cross the safe line
    python build/sheet.py out.jpg 8 220 pages/*.png   # contact sheet, for checking

`build.py` refuses 300 dpi while a slot is open or a chapter is still rough. Rendering new pictures needs `bpy==5.3.1` and the steps in `TODO.md`. The inked pictures are all in `print-art/` and `ads/art/`; the raw Blender buffers behind them were too big to keep (about 2 GB) and come back by running those steps.

## Left to do

1. Chapters 9 to 12 at 300 dpi: done December 30.
2. The bonus comic, Farty Boys, is in (December 29).
3. Fill the gaps listed above.
4. Show Ken the finished book. If the page count changes, run `cover/cover.py` again.
5. Copyright year: 2027, set on December 30.

## Ken's rules

- The name is Shrimp Detective, never the other way round.
- Do not change Volume 1's files or its output. No merge to main and no pull request unless Ken asks.
- One light review copy only. 300 dpi only once he is happy.
- White page backgrounds. Dark only for flashbacks and memories.
- All words and balloons inside KDP's safe area: 150 px from the edge of the 2138 x 3075 file. Full-bleed art is fine.
- No pages that are only text, and no thin pages.
- Ads are newspaper classifieds: one business each, words that sell that business, a picture that fits it, from his shorts or newly made. None of Volume 1's.
- No spoilers on the front pages, in the ads or in the teaser.
- Jokes are literal and deadpan.
- No author's note at the end.
- Pictures come from Blender and the ink scripts, not from a drawing AI.
