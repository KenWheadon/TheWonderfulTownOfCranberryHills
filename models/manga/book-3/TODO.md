# Shrimp Detective, Volume 3

The third collected book (KDP paperback, 7 x 10 in), built like [Volume 2](https://github.com/KenWheadon/TheWonderfulTownOfCranberryHills/blob/claude/project-thread-1gn8sx/models/manga/book-2/TODO.md). Put together December 29, 2026. **Every page is finished at 300 dpi** (Ken asked for the print run on January 1, 2027; done the same day). The chapters are in `../pages/`, their inked panels in `../print-art/`. Each page was compared with its approved rough. Volume 1's rules in [../book/TODO.md](../book/TODO.md) hold here too.

## Page plan: 258 pages

`python build/plan.py` prints it. The chapters are the six that [../VOLUME-3.md](../VOLUME-3.md) names, in its order.

| Page | What | State |
|---|---|---|
| 1 | Title: Shrimp Detective in his apron takes aim with a feather duster, and his hat flies off. "House husband." is a draft subtitle | `print-art/husband.png`, at print size |
| 2 | Copyright and credits, as a parking ticket | draft; the dedication to Jessy-Jean Kafka is in (Ken, December 31, 2026); © 2027 (Ken, January 1, 2027) |
| 3 | Contents | fills itself from `plan.py` |
| 4 | Splash: the town in front of his house | `print-art/welcome.png`, at print size |
| 5-36 | Ch 13 Smoking Gun, 32 pages | finished at 300 dpi; round 3 notes done January 1, 2027 |
| 37-70 | Ch 14 Shell Game, 34 pages | finished at 300 dpi; fourth version, to all three rounds of Ken's notes |
| 71-108 | Ch 15 Tunnel Vision, 38 pages | finished at 300 dpi; print review items 1 to 7 done January 1, 2027 |
| 109-140 | Ch 16 Cleaning House, 32 pages | finished at 300 dpi; print review items 8 to 12 done January 1, 2027 |
| 141-180 | Ch 17 Shelf Life, 40 pages | finished at 300 dpi; print review items 13 to 15 done January 1, 2027 |
| 181-228 | Ch 18 House Arrest, 48 pages | finished at 300 dpi; print review items 16 to 20 done January 1, 2027 |
| 229-244 | Bonus comic, Floppy Business, 16 pages | finished at 300 dpi; roughs approved December 29, 2026, pages 242 to 244 drawn again January 1, 2027 with every lost limb on the table; [script](../source/filmfl/SCRIPT.md) |
| 245 | Spaghetti tally | counted from the pages; the count is explained in `build/pages.py` |
| 246-247 | Residents: the neighbors | draft |
| 248-249 | The line-up | draft, drawn at print size (`build/lineup.py`). Mr. Finley, the little crab, Dry Eye Eel, Rock Salt, then Dart, the ticket inspector, the coat stand, Mr. Finley's son, the man with the cart, and the wind is number 10. Behind the glass: Shrimp Detective and the witness |
| 250-251 | Case reports 13 to 18 | draft |
| 252 | About the author | Volume 1's page |
| 253 | Thank you: dinner's ready | draft |
| 254-255 | Strange noises (sound guide) | page numbers are read from the chapters' lettering |
| 256-257 | The teaser for Volume 4 | draft, drawn at print size (see "The teaser") |
| 258 | Blank, as in Volume 2 | |

All the jokes on these pages are drafts. No chapter has an end note to take out.

## Open

- **House Special is now Cleaning House**, 32 pages: Ken's new opening and the notes for the rest. Its case report, residents, tally and noises are changed with it.
- **Smoking Gun is revised three times.** Round 3: the open revolver follows `revolver-reference.png`, every shot counts to seven. The second version has 32 pages instead of 36. Mr. Finley wears his own dark business suit in chapters 13 and 15 and on the splash; his kart is grey and his fire is new. The descent is off the title, the splash and the back pages; the book is about a house husband now.
- **Tunnel Vision is rewritten** to Ken's beat sheet, now 38 pages, and redrawn to the third round of notes and the print review. Its case report, residents and noises are changed with it: the Cheeto Clown has the Snail's place, who is not on the train any more.
- **Shelf Life is redrawn** to all three rounds of Ken's notes, 40 pages, in Extreme Big Market. Its case report picture, the cart man's picture and the tally of shots are changed with it. It has no Japanese sounds any more, so BYUU is off the noises pages.
- **House Arrest is redrawn** to all three rounds of Ken's notes, 48 pages. Its case report, Salandra's and the cart man's entries, the tally of shots and three noises are changed with it.
- Manhole Man left the residents page with chapter 13; Chief Eel has his place, a draft.

- **The bonus comic is Floppy Business** (Ken, January 1, 2027). Volume 1 has Fresh Pasta and Volume 2 has Farty Boys. An older cover for this volume, with him coming out of the hole, is only on the branch `claude/project-thread-5zv1fu`: it belongs to the descent, which the book is not about any more.
- No ads. The cover wrap is in [`cover/`](cover/README.md), approved, with its print PDF for 258 pages. Make that PDF again if the count changes.
- A chapter that changes length moves the ones after it: `plan.py` then says which `FIRST` in `../source/film/trim.py` is wrong.

## Edges

All 236 pages of that version were checked on December 31, 2026 against [KDP's margins](https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6) for 7 x 10 in with bleed: .125 in of bleed on the top, bottom and outer edge, words at least .375 in from the cut, and .5 in at the spine (151 to 300 pages). In the 2138 x 3075 file that is 150 pixels in from every side.

- `page.py` keeps balloons, captions and sounds inside by itself, but not one that is wider than the safe area. Break its line or make it smaller.
- It does not know the words that are part of the picture, such as signs. Look at those by eye: show the whole sign, or give the shop an empty board (`blank=` in chapter 13's `street()`).
- `build/swap_pages.py` puts single new pages into a chapter's rough PDF and leaves the rest alone.

## Run it

    pip install pillow numpy opencv-python-headless reportlab qrcode pikepdf
    cd models/manga/book-3
    python build/plan.py                       # the page plan, and what is wrong with it
    python build/pages.py                      # the pages round the chapters (or name some: title contents)
    python build/build.py review.pdf 90 30     # the one light copy for reading, 17 MB
    python build/build.py print.pdf 300 92     # the print file for KDP, about 435 MB, so it is not in git

The chapters come from `../pages/NAME/`. A chapter without that folder comes out of its rough PDF (`build/rough.py`), and `build.py` refuses 300 dpi until it is there. The pictures on the other pages are cut from the finished pages: after a change to a chapter, run `python build/pages.py` again.

## The teaser

`teaser1` and `teaser2` of `build/pages.py`, pages 256-257: what Volume 4 is about (Ken, January 1, 2027, "for now"). The house is empty, the wallets are empty, the money is in burgers, burgers are at an all-time low: how do they scrape back from the bottom? The other words are a draft. Words and the price line can be changed without a render: `python build/pages.py teaser1 teaser2`.

The pictures are `print-art/tz_*.png`. To draw them again, make the workspace of chapter 18, run `build/teaser_panels.py` in its `panels.py` just before `PANELS=`, with `exec(open(...).read())`, then, without `SC`, `bash film18/render.sh tz_room tz_wallet tz_burger tz_s` and `python build/pull_teaser.py ~/w/art18`.

## The line-up

`build/lineup.py` draws the spread from the people in `print-art/lineup/`. Words, places and the wall can be changed there without a render: `python build/lineup.py`. Where Volume 1's wall measures feet and Volume 2's loudness, this one measures guilt.

Every person is drawn in the code of their own chapter, by `build/lineup_panels.py`. To draw them again, make the workspaces of chapters 13 to 18 as their hand-offs say, and run that file in the `panels.py` of `film13`, `14`, `15`, `16`, `17` and `18`, just before `PANELS=`, with `exec(open(...).read())`. Then, without `SC`:

    python film13/comic.py lu_crab lu_eel && python film13/ink.py lu_crab lu_eel
    python film14/comic.py lu_rock lu_dart && python film14/ink.py lu_rock lu_dart
    python film15/comic.py lu_fin lu_inspector && python film15/ink.py lu_fin lu_inspector
    python film16/comic.py lu_coat lu_kid && python film16/ink.py lu_coat lu_kid
    python film17/comic.py lu_cart && python film17/ink.py lu_cart
    python film18/comic.py lu_window && python film18/ink.py lu_window
    python build/lineup.py pull ~/w

Each picture takes about ten seconds at full size. `film15` also needs chapter 13's `town.py` for the cigarette.

## The two pictures of pages 1 and 4

`build/book_panels.py` stages them with chapter 15's code. In that chapter's workspace (`~/w/film15`, made as [../README.md](../README.md) says) you also need `opinion.py` and `eel.py` from Second Opinion, `house.py` from chapter 16, and Mr. Finley baked in `~/w/av13`. Copy `book_panels.py` there and run it at the end of `panels.py`, just before `PANELS=`, with `exec(open(...).read())`. Then:

    SC=.7 bash film15/render.sh welcome husband        # SC=1 for print, only when Ken asks
    python build/pull_art.py ~/w/rough15            # or ~/w/art15 after SC=1
    python build/pages.py title splash

`town=1` on a panel is a rule in `../source/film/ink.py`: a white coat, black trousers, a black suit for the Chief and a red dress.
