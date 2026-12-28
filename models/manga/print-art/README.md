# Finished pictures for the print edition

`chapter-1/` holds the inked pictures of Al Dente (7 x 10 in print edition, twice page size) before lettering, plus where the mouths, gun and hits are in each (`.json`). `16a.npz` finds the glass of the mirror on page 16. With them a page can be lettered again without rendering:

    mkdir -p ~/w && cp -r models/manga/source/film models/manga/source/fonts ~/w/ && cp -r models/manga/print-art/chapter-1 ~/w/art
    cd ~/w && python film/page.py
    python film/printbook.py al-dente-print.pdf "Shrimp Detective 1: Al Dente" 5 pages
    python film/preflight.py al-dente-print.pdf 5 pages

Needs `numpy pillow opencv-python img2pdf pypdf`. `bonus.png` and `bonus_a.png` are the little Shrimp of the bonus page stand-in.
