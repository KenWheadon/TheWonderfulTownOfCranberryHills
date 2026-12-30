"""look.py SHOT... : finished pictures with their words on, 12 per shot, one sheet each in out/look/"""
import bpy,sys,os,glob; sys.path.insert(0,'film')
from shots import SHOTS; from supers import draw; from PIL import Image
os.makedirs('out/look',exist_ok=True)
for s in SHOTS:
    if s['id'] not in sys.argv[1:]: continue
    F=sorted(glob.glob(f"out/hd/draft/{s['id']}/0*.png")); n=len(F)
    if n<12: print(s["id"],n,"of too few yet"); continue
    o=Image.new('RGB',(1920,1080))
    for k in range(12):
        i=round(k*(n-1)/11); im=draw(Image.open(F[i]).convert('RGB'),s.get('sup') or [],i/24); o.paste(im.resize((480,270)),(480*(k%4),270*(k//4)))
    o.crop((0,0,1920,810)).save(f"out/look/{s['id']}.jpg",quality=88); print(s['id'],n,'of',round(s['s']*24))
