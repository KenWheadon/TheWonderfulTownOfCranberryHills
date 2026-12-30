# Shrimp Detective, the book cover

[`shrimp-detective-cover.pdf`](shrimp-detective-cover.pdf) is the wrap for the Amazon KDP paperback: back, spine and front in one page, 7 x 10 in book, 600 dpi, CMYK. This one is for **262 pages** (spine 0.590 in), the page plan in [`../book/TODO.md`](../book/TODO.md): 4 front pages, the six chapters and Fresh Pasta, the case reports, two ad pages and 11 back pages.

![The cover](shrimp-detective-cover-preview.jpg)

## When the page count changes

    pip install numpy pillow opencv-python-headless pikepdf
    python cover.py 230            # the new number of pages
    python cover.py the-book.pdf   # or let it count them

It rewrites the PDF and the preview here in about 30 seconds, then checks them against KDP's rules and ends with `PASS`. A second argument sends them to another folder. An odd count is rounded up. The spine is pages x 0.002252 in, which holds for standard color on white paper only. The spine lettering grows with it. Tested at 190, 230 and 300 pages; very thin books fail the check because the spine words get too small.

## What is where

- `cover.py`: the layout. The words are in `TEXT` at the top. The blurb on the back is a placeholder until Ken writes one.
- `art/`: the cut-out figures, from the finished pictures of chapters 1 to 4. Nothing needs rendering. If a chapter is redrawn, replace the matching file.
- `plates.py`: how the front plates were changed for Ken (Dec 29): the Cheato bag became its own picture, `art/bag.png`, so it can stand anywhere, and the back left plate got light meatballs. Not needed again.
- `lettering.py`: the manga's lettering. The fonts are in `../source/fonts/`.

KDP prints its barcode over the lower right of the back cover, and its help says covers with words or pictures there are rejected. Ken had the spaghetti car taken out (Dec 29), so that corner stays plain red: no words, no art, no impact lines. `cover.py` checks this. `art/car.png` is no longer used.

## Licence

The cover art and layout are © 2026 Ken Wheadon, all rights reserved, as part of the published book. The repository's CC BY-NC 4.0 licence does not cover this folder's pictures and PDF. The scripts are under the PolyForm Noncommercial 1.0.0 licence, like the other code.
