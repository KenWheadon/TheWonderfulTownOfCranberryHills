import sys,os,json;from PIL import Image,ImageDraw
ed=json.load(open('~/w/edit.json'))['ed'];st=int(sys.argv[1]);fs=[f for f in range(0,1675,st) if os.path.exists(f'~/w/fr/{f:05d}.jpg') and f>=int(sys.argv[2]) and f<int(sys.argv[3])][:30]
im=Image.new('RGB',(5*384,-(-len(fs)//5)*216))
for i,f in enumerate(fs):
    n=[e for e in ed if e[1]<=f][-1];a=Image.open(f'~/w/fr/{f:05d}.jpg').resize((384,216));ImageDraw.Draw(a).text((4,2),f'{n[0]} {(f-n[1])/24:.1f}',fill=(255,255,0));im.paste(a,(i%5*384,i//5*216))
im.save('~/w/t/look.jpg',quality=85)
