import glob,os,card as C
from PIL import Image,ImageDraw,ImageFont
q=sorted(glob.glob('../out/board/S24/*.png'))[-1]; im=Image.open(q).convert('RGBA').resize((960,540)); o=Image.new('RGBA',im.size); d=ImageDraw.Draw(o); FT=lambda w,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s); C.title(d,FT,255)
for y,s,w,z,_ in C.LINES: d.text((480,y),s,font=FT(w,z),anchor='mm',fill=(255,240,214,255),stroke_width=4,stroke_fill=(*C.EDGE,255))
os.makedirs('../out/title',exist_ok=True); Image.alpha_composite(im,o).convert('RGB').save('../out/title/S24_'+os.path.basename(q))
