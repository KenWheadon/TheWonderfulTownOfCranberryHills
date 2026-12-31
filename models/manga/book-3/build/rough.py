"""rough.py : the approved rough pages of a chapter, taken out of its rough PDF and set on the book's page size, in ../rough/NAME/ (not in git).

plan.py runs it by itself when a chapter has no finished pages in ../../pages/NAME/ yet. The finished pages take over as soon as they are
there. A page in ../rough-fix/NAME/ takes the place of the one in the PDF: a rough page that the book needs different, such as one without its end note.
Good for the review copy only: build.py stops at 300 dpi while a chapter is still rough."""
import os, shutil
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
    # the bleed that the PDF does not have: the edge of the picture, mirrored
    m = Image.Transpose.FLIP_LEFT_RIGHT; v = Image.Transpose.FLIP_TOP_BOTTOM; r = W - x - w; b = H - y - h
    if x: o.paste(im.crop((0, 0, x, h)).transpose(m), (0, y))
    if r > 0: o.paste(im.crop((w - r, 0, w, h)).transpose(m), (x + w, y))
    if y: o.paste(o.crop((0, y, W, 2 * y)).transpose(v), (0, 0))
    if b > 0: o.paste(o.crop((0, y + h - b, W, y + h)).transpose(v), (0, y + h))
    return o
def make(pdf, out):
    """a chapter always starts on a right-hand page, so its even pages are right"""
    fix = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../rough-fix', os.path.basename(out)); F = [os.path.join(fix, f) for f in sorted(os.listdir(fix))] if os.path.isdir(fix) else []
    if os.path.isdir(out) and os.path.getmtime(out) > max(os.path.getmtime(f) for f in [pdf, *F]): return out
    shutil.rmtree(out, ignore_errors=True); os.makedirs(out)      # a chapter that got shorter must not keep its old last pages
    for i, im in enumerate(pages(pdf)): lay(im, i % 2 == 0).save(f'{out}/{i:02d}.png', compress_level=1)
    for f in F: shutil.copyfile(f, f'{out}/{os.path.basename(f)}')
    os.utime(out); print('rough pages', os.path.basename(out)); return out
