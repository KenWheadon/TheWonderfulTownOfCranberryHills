"""story.py OUT.jpg : the storyboard of Bass, Pike & Roe, two pictures across so it reads on a phone. Pictures come from t/ (B.sh)"""
import sys,textwrap,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import supers
f=lambda w,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
CREDIT='Motion data from mocap.cs.cmu.edu. The database was|created with funding from NSF EIA-0196217.'
SMALL='Bass, Pike & Roe is not responsible for papers, pens, curtains or marriages. Results are permanent. So is the fire.'
SUP=dict(name=[(.30,1.9,'BASS, PIKE & ROE','sell')],offer=[(.05,.95,'YOUR PAPERWORK?','sell'),(.95,2.1,'GONE BY FIVE!','sell')],div=[(.05,1.25,'DIVORCE PAPERS?','sell'),(1.25,1.95,'GONE!','sell'),(1.95,2.9,'STILL MARRIED!','sell')],
 print=[(.05,.95,'SMALL PRINT?','sellmid'),(.95,1.9,'GONE!','sellmid')],evid=[(.05,.72,'EVIDENCE?','sell'),(.72,1.75,'GONE!','sell')],book=[(0,9,CREDIT,'credit')])
def smallprint(im,k):
    """the legal line at the foot of the picture. k 0..1: how much of it has burnt"""
    W,H=im.size;ov=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(ov);y0=int(H*.885);d.rectangle((0,y0,W,H),fill=(12,12,14,205));fn=f('SemiBold',round(W*.0172));d.text((W/2,(y0+H)/2),SMALL,font=fn,fill=(245,243,238,255),anchor='mm')
    if k>0:
        rng=np.random.default_rng(3);n=sum(np.asarray(Image.fromarray((rng.random((max(2,H//s),max(2,W//s)))*255).astype('uint8')).resize((W,H),Image.BICUBIC),float)*g for s,g in((60,.5),(22,.3),(8,.2)))/255
        X=np.arange(W)[None]/W;dist=np.abs(X-.32)+.16*(n-.5)*2;e=dist-k;a=np.asarray(ov).astype(float);band=np.arange(H)[:,None]>=y0;a[...,3]*=e>0;glow=np.exp(-np.abs(e)/.010)*(e>-.012)*band;char=np.clip(e/.05,0,1)
        a[...,:3]*=char[...,None]*.9+.1;b=np.asarray(Image.alpha_composite(im.convert('RGBA'),Image.fromarray(a.astype('uint8'))).convert('RGB')).astype(float);b+=glow[...,None]*np.array([255,120,25]);g=Image.fromarray(np.clip(glow*255,0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(W/70));b+=np.asarray(g)[...,None]/255*np.array([255,90,15])*1.6;return Image.fromarray(np.clip(b,0,255).astype('uint8'))
    return Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB')
def words(im,n,t):
    if n=='print':im=smallprint(im,max(0,min(1,(t-.9)/.6))*.75)
    return supers.draw(im,SUP.get(n,[]),t)
LEN=dict(name=1.9,offer=2.1,ash=1.4,div=2.9,print=1.9,evid=4.9,line=2.75,book=2.1)
P=[('name',.08,'1a. The banner','A paper banner across the office. Something on the other side is revving.','SOUND: a go-kart.'),
('name',.9,'1b. The name','Mr. Finley drives his go-kart through it, on fire.','FINLEY: Bass, Pike and Roe!'),
('offer',1.0,'2. The offer','He slaps both hands on your paperwork. Somebody is waiting behind him with a folder.','FINLEY: Your paperwork? Gone by five!'),
('ash',.5,'3a. The proof','Nobody speaks. The paperwork is being handled.','SOUND: whoosh.'),
('ash',1.2,'3b. The proof','Done. His boss has seen this before.','SOUND: a little ash settling.'),
('div',.6,'4a. Divorce papers','Clients. They hand him their divorce papers.','FINLEY: Divorce papers?'),
('div',1.3,'4b. Divorce papers','He takes them. That is all it needs.','FINLEY: Gone!'),
('div',2.5,'4c. Divorce papers','The couple slowly look at each other.','FINLEY: Still married!'),
('print',.3,'5a. The small print','He sees the small print on your own screen.','FINLEY: Small print?'),
('print',1.2,'5b. The small print','He touches it, and it burns off the picture.','FINLEY: Gone!'),
('evid',.3,'6a. Next, please','He turns to the client who has been waiting since shot 2, and takes hold of the folder.','FINLEY: Evidence?'),
('evid',1.5,'6b. Next, please','A hole burns open. Shrimp Detective has been behind it all along. The music stops.','FINLEY: Gone!'),
('evid',2.9,'6c. Next, please','The camera does not move. Nobody does.','SOUND: nothing at all. Then a click.'),
('evid',3.6,'6d. Next, please','','SOUND: BANG.'),
('evid',4.7,'6e. Next, please','Mr. Finley is spaghetti. He is still on fire. His tie lands on top.','SOUND: a wet slump, then a crackle.'),
('line',1.,'7. The line','He tells us what this was.','SHRIMP DETECTIVE: Destroying evidence is a crime.'),
('book',1.,'8. The book','The clock says five. His boss has the last word.','BOSS: Gone by five.')]
if __name__=='__main__':
    ST={};a=0
    for n,l in LEN.items():ST[n]=a;a+=l
    C=2;W,H=768,432;TH=176;M=32;R=-(-len(P)//C);TOP=196;im=Image.new('RGB',(C*(W+M)+M,TOP+R*(H+TH+M)+64),(247,244,238));d=ImageDraw.Draw(im);d.text((M,26),'BASS, PIKE & ROE',font=f('ExtraBold',58),fill=(178,28,20));d.text((M,102),"A commercial for Mr. Finley's firm, with Shrimp Detective, Volume 3.",font=f('SemiBold',29),fill=(60,56,52));d.text((M,144),f'Storyboard, version 1. {len(LEN)} shots, about {a:.0f} seconds.',font=f('Medium',27),fill=(80,76,72))
    for i,(n,t,ti,what,say) in enumerate(P):
        x,y=M+i%C*(W+M),TOP+i//C*(H+TH+M);p=Image.open(f't/{n}_{str(t).lstrip("0") if t<1 else str(t)[:-2] if str(t).endswith(".0") else t}.jpg').convert('RGB');p=words(p,n,t);im.paste(p.resize((W,H),Image.LANCZOS),(x,y));p.save(f'out/{i:02d}.png')
        d.text((x,y+H+14),ti,font=f('Bold',29),fill=(178,28,20));d.text((x+W,y+H+20),f'{ST[n]:.1f} to {ST[n]+LEN[n]:.1f} s',font=f('Medium',22),fill=(110,105,100),anchor='ra');yy=y+H+54
        for l in textwrap.wrap(say,54):d.text((x,yy),l,font=f('SemiBold',25),fill=(28,26,24));yy+=33
        for l in textwrap.wrap(what,60):d.text((x,yy),l,font=f('Regular',25),fill=(70,66,62));yy+=31
    d.text((M,im.height-52),"The book cover is a stand-in: Volume 3's draft title page. The real cover isn't settled yet.",font=f('Medium',25),fill=(80,76,72));im.save(sys.argv[1],quality=90);print(im.size,round(a,2))
