"""splash_fix.py WEL.png WEL_NOMEL.png : takes Melikoi off the page-4 splash (pages/splash.png). Both inputs are the
inked 'wel' and 'wel_nomel' shots (book_panels.py), rendered the same way; where they differ is Melikoi, and only
there does the splash take the picture without him. Run once; already applied to pages/splash.png on Dec 29."""
import sys, os, numpy as np, cv2
from PIL import Image, ImageFilter
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pages', 'splash.png')
a = Image.open(sys.argv[1]).convert('RGB').resize((2138, 2200), Image.LANCZOS); b = Image.open(sys.argv[2]).convert('RGB').resize((2138, 2200), Image.LANCZOS)
d = (np.abs(np.asarray(a).astype(int) - np.asarray(b).astype(int)).max(2) > 40).astype(np.uint8)
m = cv2.morphologyEx(d, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)); n, lb, st, _ = cv2.connectedComponentsWithStats(m)
k = np.isin(lb, [i for i in range(1, n) if st[i, 4] > 4000]).astype(np.uint8)
S = Image.open(P).convert('RGB'); top = S.crop((0, 0, 2138, 2200))
top.paste(b, (0, 0), Image.fromarray(cv2.dilate(k, np.ones((15, 15), np.uint8)) * 255).filter(ImageFilter.GaussianBlur(3)))
t = np.asarray(top).astype(int); blue = ((t[..., 2] - t[..., 0]) > 60).astype(np.uint8)      # his blue, anywhere left over
top.paste(b, (0, 0), Image.fromarray(cv2.dilate(blue, np.ones((21, 21), np.uint8)) * 255).filter(ImageFilter.GaussianBlur(2)))
S.paste(top, (0, 0)); S.save(P, dpi=(300, 300))
