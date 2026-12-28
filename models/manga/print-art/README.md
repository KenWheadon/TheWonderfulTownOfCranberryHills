# Finished pictures for the print edition

`chapter-6/` holds the inked pictures of Second Opinion (7 x 10 in print edition, twice page size) before lettering, plus where the mouths, gun and hits are in each (`.json`). With them a page can be lettered again without rendering:

    mkdir -p ~/w && cp -r models/manga/source/film models/manga/source/film6 models/manga/source/fonts ~/w/ && cp -r models/manga/print-art/chapter-6 ~/w/art6
    cd ~/w && for f in page trim printbook preflight; do ln -s ../film/$f.py film6/$f.py; done
    PYTHONPATH=film6 python film6/page.py

Change `film6/letters.py`, run `page.py` again, then bind and check with `printbook.py` and `preflight.py` as in `source/film/COMIC-README.md` (first page 135, pages in `pages6`). Needs `numpy pillow opencv-python img2pdf pypdf`.
