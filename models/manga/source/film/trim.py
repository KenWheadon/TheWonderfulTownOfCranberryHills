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
# pages each chapter takes in the book, its cover included. Always even, so that every cover falls on a right-hand page. A redrawn chapter changes only its own line
SPAN={'':28,

      '2':30,

      '3':36,

      '4':42,

      '5':38,

      '6':46,

      '7':44,

      '8':42,

      'fp':30,      # the bonus comics always last: Fresh Pasta
      'fb':32}      # and Farty Boys
FIRST={k:5+sum(list(SPAN.values())[:i]) for i,k in enumerate(SPAN)}      # the book page each chapter's cover falls on
FIRST['12']=217      # chapter 12 is in Volume 2, which numbers its own pages
FIRST['9']=91         # so is chapter 9
FIRST['10']=129      # chapter 10 too: 41 pages
FIRST['11']=171      # and so is chapter 11 (book-2/build/plan.py)
FIRST['13']=5      # chapter 13 opens Volume 3, which numbers its own pages: after the title pages, as in Volume 1
FIRST['14']=37     # chapter 14 follows it (32 pages); may still move with chapter 13
FIRST['15']=71     # and chapter 15 follows that one (34 pages)
FIRST['16']=109    # chapter 16, after the subway chapter; moves with the chapters before it. Must stay odd
FIRST['17']=141    # chapter 17, the grocery shopping, after that one; moves with the chapters before it. Must stay odd
FIRST['18']=181    # chapter 18, the last of Volume 3 (48 pages); moves with the chapters before it. Must stay odd
FIRST['19']=5      # chapter 19 opens Volume 4, which numbers its own pages. Must stay odd
FIRST['20']=45     # chapter 20 (36 pages) follows chapter 19 (40 pages); moves with it. Must stay odd
FIRST['21']=81     # chapter 21 (36 pages) follows chapter 20 (36 pages); moves with it
FIRST['22']=117    # chapter 22 (34 pages) follows chapter 21 (36 pages); moves with it. Must stay odd
FIRST['23']=151    # chapter 23 (32 pages) follows chapter 22 (34 pages); moves with it. Must stay odd
FIRST['24']=183    # and chapter 24
FIRST['25']=5      # chapter 25 opens Volume 5, which numbers its own pages again
FIRST['26']=41
FIRST['27']=75
FIRST['28']=109
FIRST['29']=143
FIRST['30']=177
FIRST['fl']=229    # Floppy Business, the bonus comic of Volume 3, after chapter 18; moves with it. Must stay odd
def number(book,name): return FIRST[book]+int(name)    # page '00' is the chapter's cover
def right(n): return n%2==1
def cut(n):
    """the trimmed page inside the file: left, top, right, bottom"""
    b=BLEED_IN*DPI; return (0,b,PW-b,PH-b) if right(n) else (b,b,PW,PH-b)
def at(x,y):
    """a place on the old 2000 x 2900 sheet (its panels began 80 from the edge) -> the same place inside the safe area"""
    return SAFE+(x-80)*(PW-2*SAFE)/1840,SAFE+(y-80)*(PH-2*SAFE)/2740
