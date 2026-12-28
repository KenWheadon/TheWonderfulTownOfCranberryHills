"""trim.py : the printed book (Amazon KDP paperback). One place for its size, margins and chapter order; everything is in pixels at 300 dpi.
The picture file is the trimmed page plus bleed on the top, the bottom and the OUTSIDE edge, never on the spine side."""
DPI=300
TRIM_IN=(7.,10.); BLEED_IN=.125; FILE_IN=(TRIM_IN[0]+BLEED_IN,TRIM_IN[1]+2*BLEED_IN)
SAFE_IN=.375                       # lettering and page numbers stay this far inside the cut edges
SPINE_IN=.5                        # and this far from the spine (KDP asks for .5 from 151 to 300 pages)
PW,PH=2138,3075                    # FILE_IN at 300 dpi, rounded up
SAFE=150                           # .5 in from the file's edge: .5 at the spine, .125 bleed + .375 on the other three. Same number on both sides, so a page can move from left to right without a re-render
FOOT=62                            # room under the panels for the page number
GT=25                              # gutter between panels
NUM=(PW/2,PH-SAFE-19)              # middle of the page number
MINLINE=3                          # .75 pt, KDP's thinnest line
FIRST={'':5,'2':33,'3':55,'4':79,'5':109,'6':141}      # the book page each chapter's cover falls on (always odd, a right-hand page)
def number(book,name): return FIRST[book]+int(name)    # page '00' is the chapter's cover
def right(n): return n%2==1
def cut(n):
    """the trimmed page inside the file: left, top, right, bottom"""
    b=BLEED_IN*DPI; return (0,b,PW-b,PH-b) if right(n) else (b,b,PW,PH-b)
def at(x,y):
    """a place on the old 2000 x 2900 sheet (its panels began 80 from the edge) -> the same place inside the safe area"""
    return SAFE+(x-80)*(PW-2*SAFE)/1840,SAFE+(y-80)*(PH-2*SAFE)/2740
