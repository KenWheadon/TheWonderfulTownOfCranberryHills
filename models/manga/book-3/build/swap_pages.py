"""swap_pages.py CHAPTER.pdf NN=PAGE.png [NN=PAGE.png ..] : puts single new rough pages into a chapter's rough PDF. Every other page stays the file it was.

    python build/swap_pages.py ../shelf-life-chapter-17-rough.pdf 03=~/w/roughpages17/03.png      # 00 is the cover. Floppy Business works too

PAGE.png is what page.py writes, bleed included. It is cut to 7 x 10 and put on the PDF's own palette, as review.py does."""
import os, sys, re, zlib
import pikepdf
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../../source/film')
import trim
def main(pdf, *pairs):
    c = re.search(r'chapter-(\d+)', os.path.basename(pdf)); first = trim.FIRST[c.group(1) if c else 'fl']; new = {int(a.split('=')[0]): os.path.expanduser(a.split('=', 1)[1]) for a in pairs}; i = 0
    with pikepdf.open(pdf, allow_overwriting_input=True) as d:
        for p in d.pages:
            X = [x for x in p.get('/Resources', {}).get('/XObject', {}).values() if x.get('/Subtype') == '/Image'] if '/Resources' in p else []
            if not X: continue      # the script in front
            n = i; i += 1
            if n not in new: continue
            x = X[0]; old = pikepdf.PdfImage(x).as_pil_image()
            if old.mode != 'P': sys.exit(f'page {n:02d}: expected a picture with a palette, this one is {old.mode}')
            im = Image.open(new.pop(n)).convert('RGB').crop([round(v) for v in trim.cut(first + n)]).resize(old.size, Image.LANCZOS); q = im.quantize(palette=old, dither=0)
            x.write(zlib.compress(q.tobytes(), 9), filter=pikepdf.Name.FlateDecode); x.BitsPerComponent = 8
            if '/DecodeParms' in x: del x['/DecodeParms']
            print(f'page {n:02d} (book page {first + n}) is new')
        if new: sys.exit(f'no such pages: {sorted(new)}, so nothing was changed')
        d.save(pdf)
if __name__ == '__main__': main(sys.argv[1], *sys.argv[2:])
