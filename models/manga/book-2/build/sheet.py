import sys,os
from PIL import Image,ImageDraw
from concurrent.futures import ProcessPoolExecutor
def th(a):
    f,w=a; im=Image.open(f).convert('RGB'); im.thumbnail((w,9999)); return im
def sheet(files,out,cols,w,label=True):
    with ProcessPoolExecutor(4) as e: ims=list(e.map(th,[(f,w) for f in files]))
    h=max(i.height for i in ims); rows=-(-len(ims)//cols); S=Image.new('RGB',(cols*(w+8),rows*(h+8)),(90,120,200)); d=ImageDraw.Draw(S)
    for k,i in enumerate(ims):
        x,y=(k%cols)*(w+8),(k//cols)*(h+8); S.paste(i,(x,y))
        if label: d.rectangle((x,y,x+60,y+16),fill=(255,255,0)); d.text((x+3,y+3),os.path.basename(files[k])[:-4],fill=(0,0,0))
    S.save(out,quality=88); print(out,S.size)
if __name__=='__main__':
    out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); sheet(sys.argv[4:],out,cols,w)
