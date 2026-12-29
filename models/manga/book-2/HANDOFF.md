# Hand-off: Shrimp Detective, Volume 2

Written December 29, 2026, for whoever picks the book up next. Branch: `shrimp-detective-volume-2`. No pull request, nothing merged to main. `TODO.md` beside this file has the full page plan, the changes made to chapters 7 and 8, the ads table and the render steps; this is the short version.

## Done

- The branch holds main as of `11cee40` with Volume 1's book build merged in, and everything for this book in `models/manga/book-2/`. Main has since gained a wiki update (`6f9d7a1`), not merged here; it touches no manga.
- A plan for six chapters (7 to 12) and a bonus comic: 296 pages for now, in `build/plan.py`.
- Chapters 7, Noise Complaint (book pages 5-48), and 8, Root Cause (49-90), are in. 23 of their pages are lettered again in `chapters/` so whole balloons stay inside KDP's safe area. The originals in `../pages/` are untouched.
- Drawn new for this book: title, copyright form, contents, splash, two case report pages, two classified ad pages with ten pictures, spaghetti tally, two residents pages, the line-up spread, teaser, thank you, two pages on noises. The author page is Volume 1's, used as it is.
- Chapters 11, Joy Ride (171-215), and 12, Bench Warrant (217-253), are in, in their approved rough pages, taken from the rough PDFs by `build/rough.py`. Finished pages in `../pages/joy-ride/` and `../pages/bench-warrant/` replace them by themselves.
- Marked slots for everything that is missing. The review PDF (221 pages, standing for the 296) was looked through as small page images. The PDF is not in the repository; the command below makes it in seconds.

## Half done

- `pages/contents.png`, `case1`, `case2`, `tally`, `res2` and `teaser` have dashed gaps for what is missing: chapters 9 and 10, and Volume 3's hook. (`res2` is full now.) They are filled in `build/pages.py`.
- The sound guide has noises from 7 and 8 only.
- The dedication box on page 2 is empty on purpose. It is Ken's to write.
- Ken has the first review copy (December 29). His notes so far: page 1 is him slurping a noodle, and a cover wrap with the bongo player and the mime. Both done. Every new joke is a draft.

## Run it again

    pip install pillow numpy opencv-python-headless reportlab qrcode pikepdf
    cd models/manga/book-2
    python build/plan.py                          # the page plan, and what is missing
    python build/pages.py                         # draws the pages round the chapters (or name some: title contents)
    python build/lineup.py                        # the line-up spread
    python build/letter.py                        # chapter pages lettered for the book
    python ads/ads.py                             # the classifieds
    python build/build.py review.pdf 104 64       # the one light review copy
    python build/sheet.py out.jpg 8 220 pages/*.png   # contact sheet, for checking

`build.py` refuses 300 dpi while a slot is open or a chapter is still rough. Rendering new pictures needs `bpy==5.3.1` and the steps in `TODO.md`. The inked pictures are all in `print-art/` and `ads/art/`; the raw Blender buffers behind them were too big to keep (about 2 GB) and come back by running those steps.

## Left to do

1. Chapter 9, Market Price (branch `manga-chapter-9`: page plan and lettering, no drawn pages yet) and chapter 10 (nothing in yet): lay each in as `TODO.md`, Adding a chapter, says. Chapters 11 and 12: the 300 dpi render, when Ken asks for it.
2. The bonus comic, Farty Boys, is in (December 29).
3. Fill the gaps listed above, then Volume 3's hook on page 291.
4. Show Ken the review PDF. After his okay: the 300 dpi interior, then the cover in `cover/` again (first version made December 29), whose spine width depends on the final page count.
5. Check the copyright year before print.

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
