# Inked pictures, before lettering

`chapter-2/`, `chapter-4/`, `chapter-5/`, `chapter-6/` and `chapter-7/` hold the inked pictures of The Cut, Angel Hair, Served Cold, Second Opinion and Noise Complaint (the redraws, at twice page size) before lettering, plus where the mouths, gun and hits are in each (`.json`). With them a page can be lettered again without rendering:

    mkdir -p ~/w && cp -r models/manga/source/film models/manga/source/film6 models/manga/source/fonts ~/w/ && cp -r models/manga/print-art/chapter-6 ~/w/art6
    cd ~/w && for f in film/*.py; do [ -e film6/${f#film/} ] || ln -s ../$f film6/; done
    PYTHONPATH=film6 python film6/page.py

Change `film6/letters.py` and run `page.py` again. Then bind the PDF:

    python film6/screenbook.py OUT.pdf "Shrimp Detective 6: Second Opinion" ~/w/pages6 6

For chapter 2, 4, 5 or 7, put that number in place of every 6, and `The Cut`, `Angel Hair`, `Served Cold` or `Noise Complaint` in the title.

Needs `numpy pillow opencv-python img2pdf`.

`chapter-3/` holds the same for Finger Food. Its commands are the same with `film3`, `~/w/art3`, `~/w/pages3` and `3`. `33a.npz` says which pixels are hands, for the motion blur of the wave.

`fresh-pasta/` holds the same for the bonus comic. Its commands are the same with `filmfp`, `~/w/artfp`, `~/w/pagesfp` and `fp`.

`farty-boys/` holds the same for the second bonus comic. Its commands are the same with `filmfb`, `~/w/artfb`, `~/w/pagesfb` and `fb`.

`chapter-8/` holds the same for Root Cause. Its commands are the same with `film8`, `~/w/art8`, `~/w/pages8`, `8` and `Root Cause`.

`chapter-9/` to `chapter-12/` hold the same for Market Price, Crime of Fashion, Joy Ride and Bench Warrant. Their commands are the same with that number in `filmN`, `~/w/artN` and `~/w/pagesN`, and that title.

`chapter-13/` to `chapter-18/` and `floppy-business/` hold the same for Volume 3: Smoking Gun, Shell Game, Tunnel Vision, Cleaning House, Shelf Life, House Arrest and the bonus comic (`filmfl`).
