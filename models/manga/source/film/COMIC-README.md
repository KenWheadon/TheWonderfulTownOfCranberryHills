# Film to manga (Detective Shrimp chapters 1 and 2)
Each comic panel is a fresh camera set up inside the film's own Blender scene, turned into ink.
- `film/panels.py`, `film2/panels.py`: pages, panels, which film shot and second, camera (at, look, lens)
- `film/letters.py`, `film2/letters.py`: every bubble, caption, sound effect and drawn extra
- `film/comic.py` renders a panel (light pass + sharp geometry pass), `pack.py` packs it, `ink.py` inks it, `page.py` builds pages, `book.py` binds the PDF. film2 links to the same scripts.
Unpack to ~/w. Also needed there: chapter 1 scenes from shrimp/source/film-code.tar in film/, chapter 2 scenes from shrimp-frogs/source/film-code.tar in film2/, film-kit.tar (human, mpfb, lib), Poly Haven assets in dl/, Python 3.13 venv with bpy numpy scipy pillow opencv scikit-image OpenEXR img2pdf, fonts Comic Neue, Bangers, Dela Gothic One, Yuji Boku (all open licence) in fonts/.
Changed film files: film/film.py (R.A, R.T, R.hits), film2/film.py (R.gun, R.A).
Rough look: `SC=.4 bash film/render.sh 1a 1b; SC=.4 bash film/inkall.sh 1a 1b; SC=.4 python film/page.py 01`. Full size: same without SC. Never run more than two renders plus two inkers at once (memory).

Chapter 3 (Finger Food) is film3/: scenes from finger-food/source/film-code.tar, its voices in c3/vo/ (their names clash with chapter 2's), extra assets `python film3/getph.py m:utility_box_01 m:covered_car`. film3/ links to the shared scripts in film/ (comic, pack, exr, ink, seams, page, book, contact).

Chapter 4 (Angel Hair) is film4/: scenes from angel-hair/source/film-code.tar, its voices in c4/vo/, extra assets fetched with film4/getph.py (picture frames, painted_wooden_cabinet, dining_chair_02, ceramic_vase_01, brass_candleholders). Its ink rules are the BOOK=='4' lines in film/ink.py. A panel can hide objects with P[id]['hide'], for example Shrimp's tail.

Chapter 5 (Served Cold, draft 2) is film5/: scenes from served-cold/source/film-code.tar, its voices in c5/vo/. It has a second spot colour, blue (24,98,222), only for Melikoi, his name on the card and his eye beams (the BOOK=='5' lines in film/ink.py). `pl` on a panel raises the threshold for noodle lines, for dense far-off noodles.

## Chapter 6, Second Opinion
Scenes come from `second-opinion/source/film-code.tar`; copy its `film/` to `film6/`, link the shared scripts, and add `R.A=A; R.T=T; R.hits=[]` before `R.go=tick` in `film6/film.py`. 33 pages, 74 panels. The ink rules are under `BOOK=='6'` in `ink.py`: blackboard white on black, pale metal tools on page 9, Salandra's dress, the cart, rocket fins, parachute and umbrella in red. Blue stays reserved for Melikoi (chapter 5).

## Print edition (7 x 10 in, Amazon KDP)
`film/trim.py` holds the book's size, margins and the page each chapter starts on. A chapter whose `panels.py` says `PRINT=True` (chapters 1 and 2 so far) is laid out for it: 300 dpi, bleed, a wider spine margin, book page numbers, lines of at least .75 pt, and lettering that is moved in from the cut by itself.

    bash film/render.sh PANELS..; bash film/inkall.sh PANELS..; python film/page.py
    python film/printbook.py al-dente-print.pdf "Shrimp Detective 1: Al Dente" 5 ~/w/pages
    python film/preflight.py al-dente-print.pdf 5 ~/w/pages

New dialogue only needs `letters.py` changed and the last three steps from `page.py` on; no rendering. `bonus.py` makes the "Bonus page waiting" stand-in, which `printbook.py` adds after a chapter with an odd number of pages (render and ink the panel `bonus` first). `book.py` still makes the screen edition of the other chapters.

Chapter 2 is the same with `film2/`: run `setup_film.py the-cut --to ~/w`, rename `film/` to `film2/`, put the shared scripts back in `film/` and link them into `film2/` (now also `trim.py`, `preflight.py`, `printbook.py` and `bonus.py`), then

    python film2/printbook.py the-cut-print.pdf "Shrimp Detective 2: The Cut" 27 ~/w/pages2
    python film2/preflight.py the-cut-print.pdf 27 ~/w/pages2

With 16 GB and no other work, three `comic.py` workers and one inker fit in memory for chapter 2.
