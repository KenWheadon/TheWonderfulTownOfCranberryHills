# Book-only fixes to two pages that were already drawn: the contents page's bottom line and the
# second case-reports page's title. Do not run on the finished pages: fitsafe.py has since shrunk them into the
# safe area, so these places no longer fit. For small wording fixes on the finished pages see refs.py.
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from design import *
# ---- contents (page 3): the back-matter line, for the 264-page plan
im=Image.open(OUT+'contents.png').convert('RGB'); d=ImageDraw.Draw(im)
d.rectangle((162,2710,1976,2774),fill=WH)
d.text((1069,2742),'FRESH PASTA: PAGE 223. RESIDENTS AND MORE: PAGE 252. HOW TO READ THE NOISES: PAGE 260',font=CB(38),fill=K,anchor='mm')
im.save(OUT+'contents.png')
# ---- case reports, cases 4-6 (page 256): same "CASE REPORTS" head as page 96. Above y 485 the two
# pages differ only in the title, so the head of case1.png is copied over.
a=Image.open(OUT+'case1.png').convert('RGB'); b=Image.open(OUT+'case2.png').convert('RGB')
b.paste(a.crop((0,0,W,485)),(0,0)); b.save(OUT+'case2.png')
# ---- spaghetti tally (page 222): Shrimp shot three witnesses in Angel Hair (19b, 23a, 27a: "THREE WITNESSES.
# THREE PILES OF SPAGHETTI."); only Eye Witness himself got the empty clicks. Ken, Dec 29: the old "0" was wrong.
im=Image.open(OUT+'tally.png').convert('RGB'); d=ImageDraw.Draw(im)
d.rectangle((1112,2572,1975,2738),fill=WH)
d.text((1543,2614),'BULLETS SPENT ON WITNESSES: 3',font=CB(50),fill=K,anchor='mm')
d.text((1543,2697),'ON EYE WITNESS: 0 (HE RAN OUT)',font=CB(50),fill=K,anchor='mm')
im.save(OUT+'tally.png')
