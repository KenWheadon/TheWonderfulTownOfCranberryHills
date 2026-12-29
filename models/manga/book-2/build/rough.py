"""rough.py : the approved rough pages of a chapter, taken out of its rough PDF and set on the book's page size, in ../rough/NAME/ (not in git).

plan.py runs it by itself when a chapter has no finished pages in ../../pages/NAME/ yet. The finished pages take over as soon as they are
there. Good for the review copy only: build.py stops at 300 dpi while a chapter is still rough."""
import io, os
import pikepdf
from PIL import Image
W, H, B = 2138, 3075, 37.5      # the print file, and its bleed: top, bottom and the outside edge
def pages(pdf):
    """the pictures of the drawn pages, in order. Pages with only text (the script in front) are left out"""
    with pikepdf.open(pdf) as d:
        for p in d.pages:
            for x in p.images.values(): yield pikepdf.PdfImage(x).as_pil_image().convert('RGB'); break
def lay(im, right):
    if im.size == (2108, 3045): x, y, w, h = 15, 15, 2108, 3045      # Joy Ride: the print file less 15 on every side
    else: x, y, w, h = (0 if right else B), B, W - B, H - 2 * B      # cut to 7 x 10 in
    x, y, w, h = round(x), round(y), round(w), round(h); im = im if im.size == (w, h) else im.resize((w, h), Image.LANCZOS); o = Image.new('RGB', (W, H), (255, 255, 255)); o.paste(im, (x, y))
    # the bleed that the PDF does not have: the last row or column of the picture, carried on
    if x: o.paste(im.crop((0, 0, 1, h)).resize((x, h)), (0, y))
    if x + w < W: o.paste(im.crop((w - 1, 0, w, h)).resize((W - x - w, h)), (x + w, y))
    if y: o.paste(o.crop((0, y, W, y + 1)).resize((W, y)), (0, 0))
    if y + h < H: o.paste(o.crop((0, y + h - 1, W, y + h)).resize((W, H - y - h)), (0, y + h))
    return o
def make(pdf, out):
    """a chapter always starts on a right-hand page, so its even pages are right"""
    if os.path.isdir(out) and os.path.getmtime(out) > os.path.getmtime(pdf): return out
    os.makedirs(out, exist_ok=True)
    for i, im in enumerate(pages(pdf)): lay(im, i % 2 == 0).save(f'{out}/{i:02d}.png', compress_level=1)
    os.utime(out); print('rough pages', os.path.basename(out)); return out
