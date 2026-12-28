"""The marble plinth on the Bureau landing used in scene 12 (stand-alone). After `from cast import *` and use_steps():
    from plinth import plinth ; PL=plinth()      # list of 3 objects, world coordinates; hide with o.hide_render
Centre at steps-local (0, 1.42), 0.72 wide, 0.46 deep, top 0.94 m above the landing (z=2.14)."""
from office import *
import bureau
def plinth(x=0.,y=1.42,h=.94,floor=1.2):
    m=bureau.M('smarble');X=120+x
    return [box('pl',X-.36,X+.36,y-.23,y+.23,floor+h-.07,floor+h,m,.008),box('pl',X-.30,X+.30,y-.18,y+.18,floor+.08,floor+h-.07,m,.004),box('pl',X-.36,X+.36,y-.23,y+.23,floor,floor+.10,m,.008)]
