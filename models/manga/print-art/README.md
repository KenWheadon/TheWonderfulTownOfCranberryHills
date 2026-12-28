# Finished pictures for the print edition

`chapter-5/` holds the inked pictures of Served Cold (7 x 10 in print edition, twice page size) before lettering, plus where the mouths, gun and hits are in each (`.json`). With them a page can be lettered again without rendering:

    mkdir -p ~/w && cp -r models/manga/source/film models/manga/source/film5 models/manga/source/fonts ~/w/ && cp -r models/manga/print-art/chapter-5 ~/w/art5
    cd ~/w && for f in page trim printbook preflight; do ln -s ../film/$f.py film5/$f.py; done
    PYTHONPATH=film5 python film5/page.py

Change `film5/letters.py`, run `page.py` again, then bind and check with `printbook.py` and `preflight.py` as in `source/film/COMIC-README.md` (first page 103, pages in `pages5`). Needs `numpy pillow opencv-python img2pdf pypdf`.
