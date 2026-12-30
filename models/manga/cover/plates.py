"""plates.py : how the front cover's plates were changed after Ken's notes (Dec 29). Needs the first version of the two pictures:
    git show 2382bf6:models/manga/cover/art/plate-clown.png > OLD/plate-clown.png   (and plate-client.png)
    python plates.py OLD
Takes the Cheato bag off the clown's plate into art/bag.png, and gives the client's meatballs the light dots of the other two plates."""
import os,sys
from PIL import Image,ImageDraw,ImageChops
INK,PAPER=(9,9,9),(255,255,255); ART=os.path.join(os.path.dirname(os.path.abspath(__file__)),'art'); OLD=sys.argv[1]; K=4
def smooth(P,n=3):
    for _ in range(n): P=[q for a,b in zip(P,P[1:]+P[:1]) for q in((a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75))]
    return P
def mask(size,P,w=0):
    m=Image.new('L',(size[0]*K,size[1]*K)); d=ImageDraw.Draw(m); Q=[(x*K,y*K) for x,y in P]
    if w: d.line(Q+Q[:2],fill=255,width=round(w*K),joint='curve')
    else: d.polygon(Q,fill=255)
    return m.resize(size,Image.LANCZOS)
def dots(size,step,r):
    m=Image.new('L',(size[0]*K,size[1]*K)); d=ImageDraw.Draw(m)
    for j in range(int(size[1]/step*2)+2):
        for i in range(int(size[0]/step)+2): x,y=(i+(j%2)/2)*step*K,j*step/2*K; d.ellipse([x-r*K,y-r*K,x+r*K,y+r*K],fill=255)
    return m.resize(size,Image.LANCZOS)
def ball(im,P,w,D):
    m=mask(im.size,P); im.paste(PAPER+(255,),(0,0),m)
    if D: im.paste(INK+(255,),(0,0),ImageChops.multiply(m,D))
    im.paste(INK+(255,),(0,0),mask(im.size,P,w))
at=lambda ox,P: [(ox+x/3,y/3) for x,y in P]          # points were read off a 3x enlargement
# ---- the client's plate: light meatballs
im=Image.open(f'{OLD}/plate-client.png').convert('RGBA'); D=dots(im.size,29,4.4)
for P,dd in(([(905,52),(1000,58),(1125,62),(1190,130),(1100,140),(925,128)],None),
          ([(600,108),(650,75),(690,35),(750,8),(800,6),(850,45),(905,80),(925,140),(895,200),(820,240),(650,262),(640,165)],D),
          ([(250,340),(270,262),(330,190),(375,140),(420,115),(530,115),(600,125),(650,165),(655,262),(600,335),(540,366),(450,390),(300,400),(262,375)],D),
          ([(1000,310),(1045,205),(1130,150),(1310,158),(1370,195),(1415,270),(1442,355),(1420,400),(1355,430),(1130,428),(1060,400),(1005,360)],D),
          ([(740,300),(800,276),(930,264),(1000,300),(1050,370),(1112,430),(1116,505),(1050,565),(990,595),(860,618),(770,595),(675,525),(655,460),(690,400),(735,350)],D),
          ([(1195,448),(1370,440),(1495,560),(1500,640),(1475,715),(1420,790),(1370,798),(1205,762),(1110,668),(1105,600),(1135,530)],D)):
    ball(im,smooth(at(420,P)) if dd else at(420,P),6,dd)
im.save(ART+'/plate-client.png',optimize=True)
# ---- the clown's plate: the bag out, the meatball that stood before it whole again
im=Image.open(f'{OLD}/plate-clown.png').convert('RGBA'); D=dots(im.size,20,3)
P=at(340,[(585,85),(750,68),(900,42),(1150,5),(1280,0),(1262,120),(1235,300),(1170,690),(1150,890),(470,890),(470,740),(505,640),(520,500),(545,380),(570,220)])
bag=Image.new('RGBA',im.size); bag.paste(im,(0,0),mask(im.size,P)); b=ImageDraw.Draw(bag)
low=at(340,[(540,440),(1155,350),(1100,640),(1130,890),(475,890),(520,620)]); m=mask(im.size,low); bag.paste(PAPER+(255,),(0,0),m); bag.paste(INK+(255,),(0,0),ImageChops.multiply(m,D))      # the small label comes off: cover.py puts a bigger one on
b.line(at(340,[(1160,350),(1100,640),(1070,890)]),fill=INK+(255,),width=5); b.line(at(340,[(548,400),(520,560),(478,890)]),fill=INK+(255,),width=5)
bag.crop(bag.getbbox()).save(ART+'/bag.png',optimize=True)
hole=mask(im.size,at(340,[(400,0),(1300,0),(1300,640),(1222,668),(1205,735),(1100,790),(790,790),(765,824),(720,836),(600,862),(478,874),(466,803),(400,790)])); im.putalpha(ImageChops.subtract(im.getchannel('A'),hole))
ball(im,smooth(at(340,[(765,850),(785,750),(850,695),(900,675),(985,652),(1050,636),(1095,655),(1140,690),(1205,745),(1212,830),(1232,885),(1195,965),(1070,985),(855,965),(805,905)])),4.5,D)
im.save(ART+'/plate-clown.png',optimize=True)
