import json, re, io, sys, subprocess, os
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor, white, black
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Frame
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from xml.sax.saxutils import escape

REPO=sys.argv[1]; OUT=sys.argv[2]; DRAFT=json.load(open(sys.argv[3])); DPI=int(sys.argv[4]); Q=int(sys.argv[5])
M=REPO+'/models/manga'
F=M+'/source/fonts/'
pdfmetrics.registerFont(TTFont('Comic',F+'ComicNeue-Bold.ttf'))
pdfmetrics.registerFont(TTFont('Bangers',F+'Bangers-Regular.ttf'))
pdfmetrics.registerFont(TTFont('Dela',F+'DelaGothicOne-Regular.ttf'))

PW,PH=7.125*inch,10.25*inch; STRIP=0.32*inch
RED=HexColor('#c8201e'); GREY=HexColor('#666666'); LIGHT=HexColor('#f4efe6')

def jp(s):
    s=escape(s)
    return re.sub(r'([\u3000-\u30ff\u4e00-\u9fff]+)',r'<font name="Dela">\1</font>',s)

c=canvas.Canvas(OUT,pagesize=(PW,PH+STRIP)); c.setTitle('Shrimp Detective — review copy (whole book as of Dec 28, 2026)')
log=[]
def strip(label,ph=PH+STRIP,pw=PW):
    c.setFillColor(white); c.rect(0,0,pw,STRIP,stroke=0,fill=1)
    c.setFillColor(HexColor('#222222')); c.setFont('Comic',9.5)
    c.drawString(0.2*inch,0.11*inch,label)
    c.setFillColor(GREY); c.setFont('Comic',7.5)
    c.drawRightString(pw-0.2*inch,0.11*inch,'Shrimp Detective review copy · not for print')

def img(im,w,h,x,y):
    im=im.convert('RGB')
    tw=int(w/inch*DPI); th=int(h/inch*DPI)
    im=im.resize((tw,th),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'JPEG',quality=Q,optimize=True); b.seek(0)
    c.drawImage(ImageReader(b),x,y,w,h)

# ---- cover
cov=M+'/cover/shrimp-detective-cover.pdf'
subprocess.run(['pdftoppm','-r',str(max(DPI,100)),'-png','-singlefile',cov,'/tmp/rev_cover'],check=True)
wrap=Image.open('/tmp/rev_cover.png')
W,H=wrap.size; wi=W/(1065.89/72)  # px per inch
front=wrap.crop((int(W-7.125*wi),0,W,H))
img(front,PW,PH,0,STRIP); strip('Cover A · front cover (as pushed, sized for 246 pages)'); c.showPage(); log.append(('Cover A','front cover','real'))
ww=1065.89; wh=738
c.setPageSize((ww,wh+STRIP)); img(wrap,ww,wh,0,STRIP); strip('Cover B · full wrap: back, spine, front (14.804 × 10.25 in, spine 0.554 in)',pw=ww); c.showPage(); log.append(('Cover B','full wrap','real'))
c.setPageSize((PW,PH+STRIP))

# ---- placeholder pages
H1=ParagraphStyle('h1',fontName='Bangers',fontSize=30,leading=32,textColor=RED)
H2=ParagraphStyle('h2',fontName='Comic',fontSize=15,leading=19,textColor=black,spaceAfter=6)
NOTE=ParagraphStyle('n',fontName='Comic',fontSize=10,leading=13,textColor=GREY,spaceAfter=8)
BODY=ParagraphStyle('b',fontName='Helvetica',fontSize=9.5,leading=12.5,textColor=HexColor('#333333'),spaceAfter=4)
LAB=ParagraphStyle('l',fontName='Comic',fontSize=10,leading=13,textColor=RED,spaceBefore=6,spaceAfter=4)

def placeholder_pages(first, n, title, planned, draft_key=None, note=None, override=None):
    lines=override if override is not None else (DRAFT.get(draft_key,[]) if draft_key else [])
    story=[]
    if lines:
        story.append(Paragraph("Draft text so far (Claude's filler from the print plan doc, for you to rewrite):",LAB))
        for l in lines:
            if l.startswith('### '): story.append(Paragraph(jp(l[4:]),ParagraphStyle('h3',parent=BODY,fontName='Helvetica-Bold',spaceBefore=5)))
            else: story.append(Paragraph(jp(l),BODY))
    for i in range(n):
        p=first+i
        c.setFillColor(LIGHT); c.rect(0,STRIP,PW,PH,stroke=0,fill=1)
        c.setStrokeColor(RED); c.setLineWidth(3); c.setDash(10,6)
        c.rect(0.3*inch,STRIP+0.3*inch,PW-0.6*inch,PH-0.6*inch,stroke=1,fill=0); c.setDash()
        fr=Frame(0.55*inch,STRIP+0.5*inch,PW-1.1*inch,PH-1.0*inch,showBoundary=0,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
        head=[Paragraph('PLACEHOLDER · NOT MADE YET',H1),
              Paragraph(escape(title)+(f'  (left half of the {n}-page spread)' if n>1 and i==0 else f'  (right half of the spread)' if n>1 else ''),H2),
              Paragraph('Planned here: '+escape(planned),NOTE)]
        if note and i==0: head.append(Paragraph(escape(note),NOTE))
        if i>0 and story: head.append(Paragraph('(draft text continued)',NOTE))
        fr.addFromList(head,c)
        if story: fr.addFromList(story,c)
        strip(f'Page {p} · {title}' + (f' ({i+1} of {n})' if n>1 else '') + ' · PLACEHOLDER')
        c.showPage()
    if story: print('WARNING overflow on',title,len(story))
    log.append((f'{first}' if n==1 else f'{first}–{first+n-1}',title,'placeholder'))

DR=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','pages')
from PIL import ImageDraw, ImageFont
NUMF=ImageFont.truetype(f'{M}/source/fonts/ComicNeue-Bold.ttf',34)
def draft(p,key,title):
    im=Image.open(f'{DR}/{key}.png').convert('RGB')
    if key not in ('contents','splash'):
        d=ImageDraw.Draw(im); d.rectangle((999,2879,1139,2925),fill=(255,255,255),outline=(9,9,9),width=4)
        d.text((1069,2902),str(p),font=NUMF,fill=(9,9,9),anchor='mm')
    img(im,PW,PH,0,STRIP)
    strip(f'Page {p} · {title} · DRAFT LAYOUT')
    c.showPage()
    log.append((str(p),title,'draft'))
DRAFTS={'Residents of Cranberry Hills':['res1','res2'],'Case reports, all stamped SOLVED':['case1','case2'],'Spaghetti tally':['tally'],'Sound effects guide':['sfx1','sfx2'],'About the author':['author']}

# ---- page plan
CH=[('al-dente','Chapter 1: Al Dente'),('the-cut','Chapter 2: The Cut'),('finger-food','Chapter 3: Finger Food'),
    ('angel-hair','Chapter 4: Angel Hair'),('served-cold','Chapter 5: Served Cold'),('second-opinion','Chapter 6: Second Opinion'),
    ('fresh-pasta','Bonus comic: Fresh Pasta')]
# closing 'From the mind of' pages left out of the collection (The Cut has its credit on its last story page)
DROP={'al-dente','finger-food','angel-hair','served-cold','second-opinion','fresh-pasta'}
spans={}
p=5
for d,t in CH:
    n=len([f for f in os.listdir(f'{M}/pages/{d}') if f.endswith('.png')])-(d in DROP)
    sp=n if d=='fresh-pasta' else n+(n%2)      # the back opens on the Residents spread, on a left page
    spans[d]=(p,n,sp); p+=sp
backstart=p
contents=['CASE FILES']+[f'{t.split(": ")[1]}  ·  {spans[d][0]}' for d,t in CH]+[f'Other evidence  ·  {backstart}']

placeholder_pages(1,1,'Title page','title, volume, your name, room to sign at conventions','Page 1: title page')
placeholder_pages(2,1,'Copyright and credits','copyright line, ISBN, licence and asset credits','Page 2: copyright and credits')
draft(3,'contents','Contents (Case Files)')
draft(4,'splash','Splash page: Welcome to Cranberry Hills')

for d,t in CH:
    first,n,span=spans[d]
    files=sorted(f for f in os.listdir(f'{M}/pages/{d}') if f.endswith('.png'))[:n]
    for i,f in enumerate(files):
        im=Image.open(f'{M}/pages/{d}/{f}')
        img(im,PW,PH,0,STRIP)
        strip(f'Page {first+i} · {t}, page {i+1} of {n}')
        c.showPage()
    log.append((f'{first}–{first+n-1}',t,'real'))
    if span>n and d=='fresh-pasta':
        placeholder_pages(first+n,1,"Author's note",'a page from you about the book, right after the bonus comic',"Page 169: author’s note")
    elif span>n:
        placeholder_pages(first+n,1,f'Open page after {t.split(": ")[1]}','one extra page so what comes next still starts on a right-hand page. Nothing chosen yet: a pin-up, a tiny comic or a wanted poster would fit, or it can stay blank')

BACK=[(2,'Residents of Cranberry Hills','a who\'s who with a picture of each resident','Pages 172 and 173: Residents of Cranberry Hills'),
      (2,'Art spread: The Line-up','new two-page picture: all the residents against a height chart, a sweating hydrant at the end, Shrimp\'s shadow over everyone',None),
      (2,'Case reports, all stamped SOLVED',"Chief Eel's file on each case",'Pages 174 and 175: case reports'),
      (1,'Cranberry Hills ads','small classified ads from around town','Page 182: Cranberry Hills ads'),
      (1,'Next volume teaser','a teaser for volume 2','Page 185: next volume teaser'),
      (1,'About the author','your bio, with a photo of you and of each cat','Page 188: about the author'),
      (1,'Thank you','a thank-you with a QR code to the YouTube playlist','Page 189: thank you'),
      (1,"Author's note",'a page from you about the book',"Page 169: author’s note"),
      (1,'Spaghetti tally','everything Shrimp has shot, counted like a scoreboard','Page 176: spaghetti tally'),
      (2,'Sound effects guide','what each Japanese sound effect means and how to say it','Pages 178 and 179: sound effects guide'),
      (1,'Blank last page','the back of the sound effects guide\'s sheet. It can stay blank, or a one-page piece can move here',None)]
p=backstart
for n,t,pl,k in BACK:
    note=None
    if k and ('sound effects' in k): note='The page numbers in this draft point to the old layout and need redoing.'
    if t in DRAFTS:
        for i,key in enumerate(DRAFTS[t]): draft(p+i,key,t)
    else: placeholder_pages(p,n,t,pl,k,note=note)
    p+=n
total=p-1
from reportlab.pdfbase.pdfdoc import PDFPageLabel as L
c.addPageLabel(0,'LETTERS_UPPER',1,'Cover ')
c.addPageLabel(2,'ARABIC',1)
c.save()
json.dump({'log':log,'total':total,'backstart':backstart,'spans':spans},open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'log.json'),'w'),indent=1)
print('total',total)
