# Finished pictures for the print edition

`chapter-4/` holds the inked pictures of Angel Hair (7 x 10 in print edition, twice page size) before lettering, plus where the mouths, gun and hits are in each (`.json`). With them a page can be lettered again without rendering:

    mkdir -p ~/w && cp -r models/manga/source/film models/manga/source/film4 models/manga/source/fonts ~/w/ && cp -r models/manga/print-art/chapter-4 ~/w/art4
    cd ~/w && for f in page trim printbook preflight; do ln -s ../film/$f.py film4/$f.py; done
    PYTHONPATH=film4 python film4/page.py

Change `film4/letters.py`, run `page.py` again, then bind and check with `printbook.py` and `preflight.py` as in `source/film/COMIC-README.md` (first page 73, pages in `pages4`). Needs `numpy pillow opencv-python img2pdf pypdf`.
