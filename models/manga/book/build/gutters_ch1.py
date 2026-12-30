"""gutters_ch1.py : chapter 1 pages 01 and 10 had black gutters between their panels (and page 01 a black
foot under them). Ken, Dec 29: black or grey backgrounds are for memories only, so they become white with
black panel borders, like the white pages. Done in the page files, because chapter 1's inked panels at this
version are not in the repository to letter the pages again. The page number is drawn again in black."""
import os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(HERE, '..', '..'); P = M + '/pages/al-dente'
NUMF = ImageFont.truetype(M + '/source/fonts/ComicNeue-Bold.ttf', 34)
PAGES = {'01': 6, '10': 15}                 # file, its printed page number
def gutters(g):
    blk = (g < 60).astype(np.uint8); wht = g > 200; seeds = []
    for x in range(40, g.shape[1] - 40, 60):          # thin black bands with a white line on both sides, top to bottom
        col = blk[:, x]; y = 0
        while y < len(col):
            if col[y]:
                y1 = y
                while y1 < len(col) and col[y1]: y1 += 1
                if 8 <= y1 - y <= 60 and wht[max(0, y - 6):y, x].any() and wht[y1:y1 + 6, x].any(): seeds.append((x, (y + y1) // 2))
                y = y1
            else: y += 1
    for y in range(40, g.shape[0] - 40, 60):          # and left to right
        row = blk[y]; x = 0
        while x < len(row):
            if row[x]:
                x1 = x
                while x1 < len(row) and row[x1]: x1 += 1
                if 8 <= x1 - x <= 60 and wht[y, max(0, x - 6):x].any() and wht[y, x1:x1 + 6].any(): seeds.append(((x + x1) // 2, y))
                x = x1
            else: x += 1
    n, lb, st, _ = cv2.connectedComponentsWithStats(blk, connectivity=4); G = np.zeros_like(blk)
    dt = cv2.distanceTransform(blk, cv2.DIST_L2, 3)
    for x, y in seeds:
        i = lb[y, x]
        if i and not G[y, x] and max(st[i, 2], st[i, 3]) > 600 and dt[lb == i].max() < 30: G[lb == i] = 1      # long and thin everywhere: a gutter, not a word or a black area in a picture
    return G
if __name__ == '__main__':
    for name, num in PAGES.items():
        f = f'{P}/{name}.png'; a = np.asarray(Image.open(f).convert('RGB')).copy(); g = a.mean(2)
        G = gutters(g)
        if name == '01':                                  # the black foot with the page number
            foot = (g < 60).astype(np.uint8); n, lb = cv2.connectedComponents(foot, connectivity=4); G[lb == lb[3040, 1069]] = 1
            G[2860:, :] |= ((g[2860:, :] < 60) | (g[2860:, :] > 200)).astype(np.uint8) * (lb[2860:, :] == lb[3040, 1069]).astype(np.uint8)
        near = cv2.dilate(G, np.ones((23, 23), np.uint8)) > 0
        line = near & (G == 0) & (g > 200)                # the white panel borders beside a gutter
        a[line] = (9, 9, 9); a[G > 0] = (255, 255, 255)
        if name == '01':
            ys, xs = np.nonzero(g[2860:2960, 980:1160] > 200)      # the old white number
            a[2860:2960, 980:1160][(g[2860:2960, 980:1160] > 200)] = 255
        im = Image.fromarray(a); d = ImageDraw.Draw(im)
        if name == '01':
            d.rectangle((960, 2870, 1180, 2950), fill=(255, 255, 255)); d.text((1069, 2906), str(num), font=NUMF, fill=(9, 9, 9), anchor='mm')
        im.save(f, dpi=(300, 300)); print(name, 'gutter px', int(G.sum()))
