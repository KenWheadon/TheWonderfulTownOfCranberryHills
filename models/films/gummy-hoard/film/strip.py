import sys,json;from PIL import Image,ImageDraw
W='~/w/';ED=json.load(open(W+'edit.json'));L=[]
for n,a,k in ED:
    if n in sys.argv[1].split(','):L+=[(n,a+int(k*q)) for q in(.05,.3,.55,.8,.97)]
im=Image.new('RGB',(5*330,-(-len(L)//5)*186));d=ImageDraw.Draw(im)
for i,(n,f) in enumerate(L):
    p=(i%5*330,i//5*186)
    try:im.paste(Image.open(W+f'fr/{f:05d}.jpg').resize((330,186)),p)
    except Exception:pass
    d.text((p[0]+4,p[1]+2),f'{n} {f}',fill=(255,255,0))
im.save(W+'t/strip.jpg',quality=88)
