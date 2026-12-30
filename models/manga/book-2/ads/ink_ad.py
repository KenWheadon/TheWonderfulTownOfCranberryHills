"""ink_ad.py NAME.. : inks Volume 2's ad pictures with Volume 1's ../../book/ads/ink_ad.py. Only the settings of each picture are here."""
import os, sys, importlib.util
H = os.path.dirname(os.path.abspath(__file__)); s = importlib.util.spec_from_file_location('ink1', H + '/../../book/ads/ink_ad.py'); names = sys.argv[1:]; sys.argv = sys.argv[:1]; m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
m.SET.update(hotel=dict(gain=1.5, hue=10, sat=.62, own=.55), meh=dict(gain=.95, own=.3), corner=dict(gain=1.15, own=.5), pocketmax=dict(gain=.95, own=.4, hue=8, sat=.8), nuggets=dict(gain=.78, own=.35, hue=9, sat=.85), bakery=dict(gain=.95, own=.45, hue=22, sat=.38), library=dict(gain=1.9, own=.55, hue=8, sat=.75), ghosts=dict(gain=1.2, own=.5), oyster=dict(gain=1.05, own=.35), fire=dict(gain=1.35, own=.5))
q = lambda x0, y0, x1, y1: (x0, y0, x1, y0, x1, y1, x0, y1)
m.SIGN.update(corner=[('board', .75, q(.20, .02, .737, .172)), ('paper', .24, q(.440, .417, .561, .588)), ('paper', .24, q(.26, .458, .371, .527)), ('board', .6, q(.466, .617, .538, .658))],
 pocketmax=[('board', .38, q(.318, .69, .648, .757)), ('paper', .42, q(.408, .808, .563, .905))], nuggets=[('board', .64, (.288, .876, .594, .876, .584, .985, .302, .985))], bakery=[('board', .74, q(.249, .83, .361, .902))],
 oyster=[('board', .62, q(0, .118, 1, .278))], library=[('paper', .40, (.472, .805, .796, .745, .798, .925, .474, .980))], hotel=[('paper', .5, q(.217, .845, .343, .928))], meh=[('board', .17, q(.585, .872, .893, .934))])
for n in names: m.ink(n); print(n)
