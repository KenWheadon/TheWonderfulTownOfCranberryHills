# Finished pictures for the print edition

`chapter-3/` holds the inked pictures of Finger Food (7 x 10 in print edition, twice page size) before lettering, plus where the mouths, gun and hits are in each (`.json`). With them a page can be lettered again without rendering:

    mkdir -p ~/w && cp -r models/manga/source/film models/manga/source/film3 models/manga/source/fonts ~/w/ && cp -r models/manga/print-art/chapter-3 ~/w/art3
    cd ~/w && for f in page trim printbook preflight; do ln -s ../film/$f.py film3/$f.py; done
    PYTHONPATH=film3 python film3/page.py

Change `film3/letters.py`, run `page.py` again, then bind and check with `printbook.py` and `preflight.py` as in `source/film/COMIC-README.md` (first page 49, pages in `pages3`). Needs `numpy pillow opencv-python img2pdf pypdf`.
