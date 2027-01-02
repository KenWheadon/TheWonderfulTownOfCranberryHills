"""The words on the picture, as a local TV ad would set them. draw(im,sup,t) -> im with the words that show at t."""
import os
from PIL import Image,ImageDraw,ImageFont
H=os.path.dirname(os.path.abspath(__file__)); f=lambda n,s:ImageFont.truetype(f'{H}/{n}',s)
def words(d,cx,y,txt,fnt,fill,edge,w):
    d.text((cx+w*.7,y+w*1.1),txt,font=fnt,fill=(20,8,6),anchor='ms',stroke_width=w,stroke_fill=(20,8,6)); d.text((cx,y),txt,font=fnt,fill=fill,anchor='ms',stroke_width=w,stroke_fill=edge)
def draw(im,sup,t):
    W,Hh=im.size; k=Hh/432
    for a,b,txt,style in sup:
        if not a<=t<b: continue
        if style=='creditleft': ImageDraw.Draw(im).multiline_text((14*k,14*k),txt.replace('|','\n'),font=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf',round(12*k)),fill=(255,255,255),stroke_width=round(2*k),stroke_fill=(24,20,18)); continue
        if style=='credit': ImageDraw.Draw(im).multiline_text((W-14*k,14*k),txt.replace('|','\n'),font=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf',round(12*k)),fill=(255,255,255),stroke_width=round(2*k),stroke_fill=(24,20,18),anchor='ra',align='right'); continue
        L=txt.split('|'); pop=min(1,.6+(t-a)/.12*.4); lim=.46 if 'left' in style or 'right' in style else .92; size=[66] if style=='title' else [58] if len(L)==1 else [50]*len(L); top='top' in style;  Y=([78] if len(L)==1 else [66,120]) if top else [216+27*(2*i-len(L)+2) for i in range(len(L))] if 'mid' in style else [392] if len(L)==1 else [348,402]; S=3; ov=Image.new('RGBA',(W*S,Hh*S)); d=ImageDraw.Draw(ov)
        for l,z,y in zip(L,size,Y):
            fn=f('LuckiestGuy-Regular.ttf',round(z*k*S*pop))
            while d.textlength(l,font=fn)>W*S*lim: z-=2; fn=f('LuckiestGuy-Regular.ttf',round(z*k*S*pop))
            words(d,W*S*(.27 if 'left' in style else .73 if 'right' in style else .5),y*k*S,l,fn,(255,214,40),(196,24,16),round(5*k*S))
        im=im.convert('RGBA'); im.alpha_composite(ov.resize((W,Hh),Image.LANCZOS)); im=im.convert('RGB')
    return im
