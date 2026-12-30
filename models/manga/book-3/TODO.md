# Shrimp Detective, Volume 3: rough book

The third collected book (KDP paperback, 7 x 10 in), built like [Volume 2](https://github.com/KenWheadon/TheWonderfulTownOfCranberryHills/blob/claude/project-thread-1gn8sx/models/manga/book-2/TODO.md). Put together December 29, 2026. **Everything is rough: no page is at 300 dpi, and the chapters still wait for Ken's notes.** Rebuilt the same day with the second review of all six chapters. Volume 1's rules in [../book/TODO.md](../book/TODO.md) hold here too.

## Page plan: 256 pages

`python build/plan.py` prints it. The chapters are the six that [../VOLUME-3.md](../VOLUME-3.md) names, in its order.

| Page | What | State |
|---|---|---|
| 1 | Title: Shrimp Detective dives down the shaft at the reader and the town comes after him. "Nobody's ever asked." is a draft subtitle | approved December 29; rough picture, `print-art/dive.png` |
| 2 | Copyright and credits, as a parking ticket | draft; the dedication to his cats and chinchillas is in, close to his own words (December 29); check the year before print |
| 3 | Contents | fills itself from `plan.py` |
| 4 | Splash: the town in front of the subway | approved December 29; rough picture, `print-art/welcome.png` |
| 5-40 | Ch 13 Smoking Gun, 36 pages | rough |
| 41-82 | Ch 14 Shell Game, 42 pages | rough |
| 83-120 | Ch 15 Tunnel Vision, 38 pages | rough |
| 121-150 | Ch 16 House Special, 30 pages | rough |
| 151-186 | Ch 17 Shelf Life, 36 pages | rough |
| 187-230 | Ch 18 House Arrest, 44 pages | rough |
| 231-246 | Bonus comic, Floppy Business, 16 pages | roughs approved December 29, ham ending included; not yet at 300 dpi; [script](../source/filmfl/SCRIPT.md) |
| 247 | Spaghetti tally | counted from the pages; the count is explained in `build/pages.py` |
| 248-249 | Residents: nobody ever asked about these people | draft |
| 250-251 | Case reports 13 to 18 | draft |
| 252 | About the author | Volume 1's page |
| 253 | Thank you: you found the bottom | draft |
| 254-255 | Strange noises (sound guide) | page numbers are read from the chapters' lettering |
| 256 | Blank, as in Volume 2 | |

All the jokes on these pages are drafts. No chapter has an end note to take out.

## Open

- No ads, line-up or teaser.
- A chapter that changes length moves the ones after it: `plan.py` then says which `FIRST` in `../source/film/trim.py` is wrong.

## Run it

    pip install pillow numpy opencv-python-headless reportlab qrcode pikepdf
    cd models/manga/book-3
    python build/plan.py                       # the page plan, and what is wrong with it
    python build/pages.py                      # the pages round the chapters (or name some: title contents)
    python build/build.py review.pdf 90 30     # the one light review copy, 20 MB

The chapters come out of their rough PDFs (`build/rough.py`). Finished pages in `../pages/NAME/` replace them by themselves; `build.py` refuses 300 dpi until all six are there. The pictures on the other pages are cut from rough pages too, so check the crops then.

## The two pictures of pages 1 and 4

`build/book_panels.py` stages them with chapter 15's code. In that chapter's workspace (`~/w/film15`, made as [../README.md](../README.md) says) you also need `opinion.py` and `eel.py` from Second Opinion, and Mr. Finley baked in `~/w/av13`. Copy `book_panels.py` there and run it at the end of `panels.py`, just before `PANELS=`, with `exec(open(...).read())`. Then:

    SC=.7 bash film15/render.sh welcome dive        # SC=1 for print, only when Ken asks
    python build/pull_art.py ~/w/rough15            # or ~/w/art15 after SC=1
    python build/pages.py title splash

`town=1` on a panel is a rule in `../source/film/ink.py`: a white coat, black trousers, a black suit for the Chief and a red dress.

## The cover wrap

`python cover/cover.py` writes the KDP wrap (back, spine, front, 600 dpi, CMYK) and its preview, takes the page count from `build/plan.py` and checks KDP's rules. Run it again when the page count changes. Volume 1 is black on red, Volume 2 red on black, this one red on white. The figures are the panels `cv_s`, `cv_f` and `cv_w`; `python build/pull_art.py ~/w/art15 cover` cuts them out. The words on the back are a draft. The cover was approved December 29.
