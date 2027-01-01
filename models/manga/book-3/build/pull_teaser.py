"""pull_teaser.py DIR : takes the four inked pictures of teaser_panels.py from a render folder (~/w/art18) into ../print-art/. Shrimp Detective is cut out, with a white line round him"""
import sys, os, cv2, numpy as np
from PIL import Image
D = os.path.expanduser(sys.argv[1]) + '/'; O = os.path.dirname(os.path.abspath(__file__)) + '/../print-art/'
for n in ('tz_room', 'tz_wallet', 'tz_burger'): Image.open(D + n + '.png').convert('RGB').save(O + n + '.png', optimize=True)
a = np.asarray(Image.open(D + 'tz_s.png').convert('RGB')).copy(); m = (np.asarray(Image.open(D + 'tz_s_a.png').convert('L').resize(a.shape[1::-1])) > 100).astype(np.uint8)
E = lambda k: cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))); a[(E(11) > 0) & (m == 0)] = 255; im = Image.fromarray(a); im.putalpha(Image.fromarray(cv2.GaussianBlur(E(11) * 255, (3, 3), 0))); im.crop(im.getbbox()).save(O + 'tz_s.png', optimize=True)
