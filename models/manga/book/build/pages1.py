"""pages1.py : book pages 1 (title) and 2 (copyright and credits). Redesigned Dec 29 after Ken's notes:
the title page is a full-bleed picture with the logo over it, the copyright page is a police evidence log."""
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from design import *
PA = M + '/print-art/'

def cover_fit(path, size, fx=.5, fy=.5):
    a = Image.open(path).convert('RGB'); s = max(size[0] / a.width, size[1] / a.height)
    a = a.resize((math.ceil(a.width * s), math.ceil(a.height * s)), Image.LANCZOS)
    x = int(min(max(a.width * fx - size[0] / 2, 0), a.width - size[0])); y = int(min(max(a.height * fy - size[1] / 2, 0), a.height - size[1]))
    return a.crop((x, y, x + size[0], y + size[1]))

def strip(im, text, cx, cy, size, rot, fill=R, col=WH, pad=(46, 22)):
    """a slanted band of colour with words on it, like tape across a door"""
    fnt = BANG(size); d0 = ImageDraw.Draw(Image.new('L', (1, 1))); bb = d0.textbbox((0, 0), text, font=fnt, anchor='mm')
    L = Image.new('RGBA', (bb[2] - bb[0] + 2 * pad[0] + 20, bb[3] - bb[1] + 2 * pad[1] + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rectangle((10, 10, L.width - 10, L.height - 10), fill=fill, outline=K, width=8)
    d.text((L.width / 2, L.height / 2 + 2), text, font=fnt, fill=col, anchor='mm')
    L = L.rotate(rot, resample=Image.BICUBIC, expand=True); im.paste(L, (int(cx - L.width / 2), int(cy - L.height / 2)), L)

# ---------------------------------------------------------------- page 1: title
im = cover_fit(PA + 'chapter-3/34a.png', (W, H), fx=.42, fy=.62); d = ImageDraw.Draw(im)
# the sky above him a little darker, so the logo reads
sky = dots((W, 1000), step=14, r=5, col=K); im.paste(sky, (0, 0), sky)
title(im, 'SHRIMP', W / 2 - 60, 330, 330, rot=-5)
title(im, 'DETECTIVE', W / 2 + 40, 640, 330, rot=-5)
strip(im, 'EVERYTHING IS A CRIME.', W / 2 + 120, 890, 92, rot=-5)
# volume and author, bottom left, as a caption box
box(im, (180, 2470, 1090, 2770), w=10)
d.text((635, 2550), 'VOLUME 1', font=BANG(120), fill=R, anchor='mm')
d.text((635, 2690), 'BY KEN WHEADON', font=BANG(84), fill=K, anchor='mm')
# evidence tag to sign at conventions, bottom right
tag = Image.new('RGBA', (1250, 330), (0, 0, 0, 0)); td = ImageDraw.Draw(tag)
td.polygon([(60, 0), (1250, 0), (1250, 330), (60, 330), (0, 165)], fill=WH); td.line([(60, 0), (1250, 0), (1250, 330), (60, 330), (0, 165), (60, 0)], fill=K, width=12)
td.ellipse((70, 140, 110, 180), outline=K, width=8)
td.text((160, 52), 'EVIDENCE', font=BANG(78), fill=R); td.text((560, 66), 'HANDLED BY:', font=CB(48), fill=K)
td.line((160, 262, 1200, 262), fill=K, width=5)
tag = tag.resize((820, 216), Image.LANCZOS).rotate(6, resample=Image.BICUBIC, expand=True); im.paste(tag, (1130, 2560), tag)
im.save(OUT + 'title.png', dpi=(300, 300))

# ---------------------------------------------------------------- page 2: copyright and credits, as the police evidence log
im = blank(); d = ImageDraw.Draw(im)
for y in range(640, 2880, 62): d.line((0, y, W, y), fill=(196, 214, 236) if False else (205, 205, 205), width=2)   # ruled paper, ink grey only
d.line((300, 560, 300, H), fill=R, width=4)
# letterhead
d.rectangle((0, 0, W, 520), fill=K)
hd = dots((W, 520), step=16, r=4, col=(70, 70, 70)); im.paste(hd, (0, 0), hd)
d.text((W / 2, 230), 'CRANBERRY HILLS POLICE DEPT.', font=BANG(120), fill=WH, anchor='mm')
d.text((W / 2, 360), 'EVIDENCE LOG  ·  CASE FILE No. 1', font=CB(56), fill=WH, anchor='mm')
d.rectangle((0, 512, W, 528), fill=R)

# exhibit A: the stool, as a photo clipped to the log
ph = Image.new('RGB', (760, 860), WH); pd = ImageDraw.Draw(ph); pd.rectangle((0, 0, 759, 859), outline=K, width=8)
pd.rectangle((40, 40, 720, 680), fill=(236, 236, 236)); sh = dots((680, 640), step=12, r=3, col=(150, 150, 150)); ph.paste(sh, (40, 40), sh)
a = Image.open(ART + 'stool.png').convert('RGBA'); a = a.crop(a.getbbox()); s = 560 / a.height; a = a.resize((int(a.width * s), 560), Image.LANCZOS); ph.paste(a, (380 - a.width // 2, 650 - a.height), a)
pd.text((380, 765), 'EXHIBIT A: THE STOOL', font=BANG(64), fill=K, anchor='mm')
ph = ph.convert('RGBA').rotate(-4, resample=Image.BICUBIC, expand=True)
shd = Image.new('RGBA', ph.size, K + (0,)); shd.putalpha(ph.getchannel('A').point(lambda v: 255 if v > 128 else 0)); im.paste(shd, (1218, 668), shd); im.paste(ph, (1200, 650), ph)
d.rounded_rectangle((1500, 615, 1560, 760), radius=22, outline=(120, 120, 120), width=10)      # paper clip
stamp(im, 'INNOCENT', 1700, 1060, 120, rot=-12)

# the log entries, left column beside the photo, then full width
y = 680
def field(label, text, x0=360, width=780, fnt=CB(46)):
    global y
    d.text((x0, y), label, font=BANG(52), fill=R); y += 66
    y = para(im, text, x0, y, width, fnt, lead=1.3) + 34
field('TITLE', 'Shrimp Detective: Everything Is a Crime. Volume 1. First edition.')
field('COPYRIGHT', '© 2026 Ken Wheadon. All rights reserved.')
field('TRADEMARKS', 'The Wonderful Town of Cranberry Hills, Shrimp Detective, and all characters, names and designs in this book are trademarks of Ken Wheadon.')
y = max(y, 1660)
field('WARNING', 'No part of this book may be copied, stored or shared in any form without written permission from the author, except for short quotes in a review.', width=1440, fnt=CB(46))
field('STATEMENT', 'This is a work of fiction. Any resemblance to real shrimp is a crime.', width=1440, fnt=CI(48))
field('ALSO AT THE SCENE', 'Motion capture data from mocap.cs.cmu.edu, created with funding from NSF EIA-0196217. Human models: MakeHuman community (CC0). Scenery and props: Poly Haven (CC0). Lettering: Comic Neue, Bangers, Dela Gothic One and Yuji Boku (SIL Open Font License). Brand names in the jokes belong to their owners, who have not endorsed this book.', width=1440, fnt=CB(40))
d.text((W - 360, 2820), 'LOGGED BY: CHIEF EEL', font=CI(40), fill=K, anchor='rm')
im.save(OUT + 'copyright.png', dpi=(300, 300))
print('bottom of log text', y)

# ---------------------------------------------------------------- page 2: dedication (Ken, Dec 29). The copyright page moved to the last page.
im = blank(); d = ImageDraw.Draw(im)
cy = 1300
d.text((W / 2, cy - 330), 'FOR', font=BANG(90), fill=R, anchor='mm')
d.text((W / 2, cy - 200), 'JESSY-JEAN KAFKA', font=BANG(150), fill=K, anchor='mm')
d.line((W / 2 - 420, cy - 90, W / 2 + 420, cy - 90), fill=R, width=6)
y = para(im, 'my wonderful and loving partner.', 400, cy - 40, W - 800, CI(60), lead=1.3, align='center') + 40
y = para(im, 'Thank you for always being so incredibly supportive, and for keeping my soul full.', 400, y, W - 800, CI(60), lead=1.3, align='center') + 70
def heart(cx, cy, s, col):
    import math
    pts = [(cx + s * 16 * math.sin(t) ** 3 / 17, cy - s * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 17) for t in [i * math.pi / 60 for i in range(121)]]
    d.polygon(pts, fill=col)
heart(W / 2, y + 60, 60, R)
d.text((W / 2, y + 200), 'Love, Ken', font=CI(56), fill=K, anchor='mm')
im.save(OUT + 'dedication.png', dpi=(300, 300))
