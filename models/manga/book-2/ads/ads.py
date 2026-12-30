"""ads.py [1|2|3] : Volume 2's two pages of THE CRANBERRY HILLS CLASSIFIEDS, into ../pages/ad-1.png and ad-2.png.
One business to an ad, and the words sell that business. Nothing from chapters 7 to 12 is given away. Every line is a draft for Ken.
The pictures in art/ are new pictures of the finished shorts' own scenes (jobs.py, shoot.py, ink_ad.py). None of Volume 1's ads is used again."""
import os, sys, importlib.util
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + '/../build', H + '/../../book/build']
import plan
s = importlib.util.spec_from_file_location('ads1', H + '/../../book/ads/ads.py'); A = importlib.util.module_from_spec(s); argv = sys.argv[:]; sys.argv = argv[:1]; s.loader.exec_module(A); sys.argv = argv; A.HERE = H
from design import *
box_, stack, shot, ad = A.box, A.stack, A.shot, A.ad; X0, X1, G = 170, W - 170, 32

def side(im, r, name, w, items, left=True, fy=.5):
    """picture beside the words"""
    box_(im, r, w=12); q = (r[0] + 26, r[1] + 26, r[0] + 26 + w, r[3] - 26) if left else (r[2] - 26 - w, r[1] + 26, r[2] - 26, r[3] - 26); shot(im, name, q, fy)
    stack(im, items, *((q[2] + 28, r[2] - 34) if left else (r[0] + 34, q[0] - 28)), r[1] + 20, r[3] - 20)

def one():
    im = blank(); A.masthead(im, 'EVENING EDITION  ·  PRICE: TWO MEATBALLS  ·  PLEASE TURN THE PAGES QUIETLY'); m = X0 + 1120
    ad(im, (X0, 542, m, 1500), 'hotel', 570, [('THE GRAND HOTEL', BANG, 150, R), ('EVERY ROOM HAS FOUR WALLS.', BANG, 82, K), ('Ceiling included. Fifth wall extra.', CB, 54, K)])
    ad(im, (m + G, 542, X1, 1500), 'meh', 600, [('BUSINESS MEH', BANG, 104, R), ('CONSULTING', BANG, 66, K), ('We look at your business.', CB, 46, K), ('Then we have lunch.', CB, 46, K)], fy=.75)
    side(im, (X0, 1532, X1, 2094), 'corner', 1010, [('THE CORNER STORE', BANG, 100, R), ("IT'S ON THE CORNER.", BANG, 82, K), ('Milk inside. Eggs also inside.', CB, 48, K), ('Corner not for sale.', CI, 46, K)], left=False)
    c = (X1 - X0 - G) // 2; y0, y1 = 2126, 2842
    ad(im, (X0, y0, X0 + c, y1), 'pocketmax', 430, [('POCKETMAX', BANG, 110, R), ('Fits in any pocket.', CB, 54, K), ('Pocket sold separately.', CI, 48, K)])
    ad(im, (X1 - c, y0, X1, y1), 'nuggets', 430, [('HAPPY CLUCK', BANG, 110, R), ('Six pieces for the price of six.', CB, 54, K), ('Sauce goes on the outside.', CI, 48, K)])
    return im

def two():
    im = blank(); A.masthead(im, 'WEEKEND EDITION  ·  PRICE: ONE BULLET  ·  NEWS CANNOT BE RETURNED ONCE READ'); c = (X1 - X0 - G) // 2
    ad(im, (X0, 542, X0 + c, 1302), 'bakery', 450, [('THE BAKERY', BANG, 112, R), ('Every loaf has an inside.', CB, 56, K), ('Crust at no extra cost.', CI, 48, K)])
    ad(im, (X1 - c, 542, X1, 1302), 'library', 450, [('PUBLIC LIBRARY', BANG, 112, R), ('Borrow some quiet.', CB, 56, K), ('Return it in the same condition.', CI, 48, K)])
    side(im, (X0, 1334, X1, 1974), 'ghosts', 1060, [('GHOST TOASTERS', BANG, 106, R), ('HAUNTED KITCHENS CLEARED', BANG, 62, K), ('We take the ghost.', CB, 54, K), ('You keep the toast.', CB, 54, K), ('Fridges by appointment.', CI, 46, K)])
    m = X0 + 1120; y0, y1 = 2006, 2842
    ad(im, (X0, y0, m, y1), 'oyster', 440, [('OYSTER BAR', BANG, 160, R), ('THE BAR IS OPEN. THE OYSTERS DECIDE FOR THEMSELVES.', BANG, 64, K), ('Bring your own pearl.', CI, 50, K)])
    ad(im, (m + G, y0, X1, y1), 'fire', 440, [('FIRE DEPARTMENT', BANG, 96, R), ('NOW DELIVERING.', BANG, 80, K), ('Water also available.', CI, 48, K)])
    return im
for k, f in (('1', one), ('2', two)):
    if len(sys.argv) < 2 or k in sys.argv[1:]: f().save(plan.BOOK + f'/pages/ad-{k}.png', dpi=(300, 300), optimize=True); print('ad', k)
