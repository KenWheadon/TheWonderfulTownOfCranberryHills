"""author_photos.py : puts Ken's photo and the four cats (Squidward, Mortimer, Optimus, Hamantha the stray)
on page 258, pages/author.png. The photos in ../photos/ are already cropped to their boxes and carry no
metadata; the originals stay out of the repository. Run on the page with its empty photo boxes."""
import os
from PIL import Image, ImageDraw, ImageFont
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); F = B + '/../source/fonts/'
BANG = lambda s: ImageFont.truetype(F + 'Bangers-Regular.ttf', s); CB = lambda s: ImageFont.truetype(F + 'ComicNeue-Bold.ttf', s)
K, R, WH = (9, 9, 9), (226, 52, 38), (255, 255, 255)
im = Image.open(B + '/pages/author.png').convert('RGB'); d = ImageDraw.Draw(im)
im.paste(Image.open(B + '/photos/ken.png'), (258, 619))
for i, (n, name, sub) in enumerate([('squidward', 'SQUIDWARD', 'HAIRLESS'), ('mortimer', 'MORTIMER', 'HAIRLESS'),
                                    ('optimus', 'OPTIMUS', 'THE MAINE COON'), ('hamantha', 'HAMANTHA', 'THE STRAY')]):
    x0 = round(230 + 436.7 * i); im.paste(Image.open(f'{B}/photos/{n}.png'), (x0, 1927))
    d.rectangle((x0 - 20, 2552, x0 + 373, 2692), fill=WH); cx = x0 + 177.5
    d.text((cx, 2600), name, font=BANG(64), fill=R, anchor='mm'); d.text((cx, 2662), sub, font=CB(34), fill=K, anchor='mm')
im.save(B + '/pages/author.png', dpi=(300, 300))
