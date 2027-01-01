# Shrimp Detective, Volume 3: the cover

The wrap for the Amazon KDP paperback (back, spine, front), for **256 pages**: 14.827 x 10.25 in, spine 0.577 in, 7 x 10 in trim, standard color on white paper. **Approved by Ken** (January 1, 2027: "Print and merge it"). The file for KDP is [`shrimp-detective-volume-3-cover.pdf`](shrimp-detective-volume-3-cover.pdf), 600 dpi CMYK. It fits 256 pages only: if the count changes, make it again as below.

![The cover](shrimp-detective-volume-3-cover-preview.jpg)

Ken asked (January 1, 2027) for Shrimp Detective as a house husband, like page 1 of the book but with a layout of its own and with others from the volume. Volume 1 is red and Volume 2 is black, so this one is white. He holds a spray bottle the way he holds his gun on Volume 1, and the suspects (Mr. Finley, Lime, Dry Eye Eel) hang on his clothes line by the shoulders, arms crossed. On the back hang Salandra's list and his hat.

The words are new: "Cleaning up this town.", "Evidence remover", the list, "The vase" and the three lines under it. "Don't shoot anything" is Salandra's line from Cleaning House.

## When the page count changes

    pip install numpy pillow opencv-python-headless pymupdf
    python cover.py            # takes the count from ../build/plan.py
    PRINT=1 python cover.py    # also writes the 600 dpi CMYK PDF for KDP (needs pikepdf)

It ends with `PASS` when the words keep KDP's distances and the barcode's corner is plain.

## What is where

- `cover.py`: the layout. The words are in `TEXT` at the top.
- `art/`: the figures, cut out. Nothing needs rendering unless a figure changes.
- `cover_panels.py`: how they are staged. Make the workspace of chapter 15 as its [hand-off](../../source/film15/HANDOFF.md) says, with `house.py` from chapter 16, and run this file in its `panels.py` just before `PANELS=`, with `exec(open(...).read())`. Then `bash film15/render.sh c3_s c3_f c3_e c3_l c3_h c3_w c3_v c3_p` and `python cover.py pull ~/w/art15`. The figures do not need the Poly Haven downloads.
- `bake_hang.py`: Mr. Finley and Dry Eye Eel in the poses on the line. Run it first; the commands are at its top.

`c3_c`, the little crab on the line, is staged but not on the cover.

The art and layout are © 2026 Ken Wheadon, all rights reserved, like the covers of Volumes 1 and 2.
