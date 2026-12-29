# Shrimp Detective, Volume 3: rough book

The third collected book (KDP paperback, 7 x 10 in), built like [Volume 2](https://github.com/KenWheadon/TheWonderfulTownOfCranberryHills/blob/claude/project-thread-1gn8sx/models/manga/book-2/TODO.md). Put together December 29, 2026. **Everything is rough: no page is at 300 dpi, and the chapters still wait for Ken's notes.** Volume 1's rules in [../book/TODO.md](../book/TODO.md) hold here too.

## Page plan: 240 pages

`python build/plan.py` prints it. The chapters are the six that [../VOLUME-3.md](../VOLUME-3.md) names, in its order.

| Page | What | State |
|---|---|---|
| 1 | Title: looking up out of the hole. "Nobody's ever asked." is a draft subtitle | draft |
| 2 | Copyright and credits, as a parking ticket | draft; the dedication is open, for Ken's words; check the year before print |
| 3 | Contents | fills itself from `plan.py` |
| 4 | Splash | stand-in: chapter 15's subway entrance. Wants a picture of its own |
| 5-40 | Ch 13 Smoking Gun, 36 pages | rough |
| 41-82 | Ch 14 Shell Game, 42 pages | rough |
| 83-120 | Ch 15 Tunnel Vision, 38 pages | rough |
| 121-150 | Ch 16 House Special, 30 pages | rough |
| 151-186 | Ch 17 Shelf Life, 36 pages | rough |
| 187-230 | Ch 18 House Arrest, 44 pages | rough |
| 231 | Spaghetti tally | counted from the pages; the count is explained in `build/pages.py` |
| 232-233 | Residents: nobody ever asked about these people | draft |
| 234-235 | Case reports 13 to 18 | draft |
| 236 | About the author | Volume 1's page |
| 237 | Thank you: you found the bottom | draft |
| 238-239 | Strange noises (sound guide) | page numbers are read from the chapters' lettering |
| 240 | Blank, as in Volume 2 | |

All the jokes on these pages are drafts. No chapter has an end note to take out.

## Open

- **The chapters do not match each other yet.** In chapter 15 his coat is grey and his hat black; everywhere else the coat is white. In chapter 16 his and Salandra's heads are pink in the close-ups; everywhere else they are red. Both are ink rules in `../source/film/ink.py`.
- **No bonus comic.** Volume 1 has Fresh Pasta and Volume 2 has Farty Boys; nothing is chosen for this one. It goes after the tally.
- No ads, line-up or teaser, and no cover wrap.
- A chapter that changes length moves the ones after it: `plan.py` then says which `FIRST` in `../source/film/trim.py` is wrong.

## Run it

    pip install pillow numpy opencv-python-headless reportlab qrcode pikepdf
    cd models/manga/book-3
    python build/plan.py                       # the page plan, and what is wrong with it
    python build/pages.py                      # the pages round the chapters (or name some: title contents)
    python build/build.py review.pdf 90 30     # the one light review copy, 19 MB

The chapters come out of their rough PDFs (`build/rough.py`). Finished pages in `../pages/NAME/` replace them by themselves; `build.py` refuses 300 dpi until all six are there. The pictures on the other pages are cut from rough pages too, so check the crops then.
