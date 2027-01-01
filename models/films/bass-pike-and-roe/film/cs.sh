cd ~/w; v/bin/python - "$@" <<'P'
import sys;from PIL import Image,ImageDraw
L=[a.replace('@','_') for a in sys.argv[1:]];C=2;W,H=640,360;im=Image.new('RGB',(C*W,-(-len(L)//C)*H))
for i,n in enumerate(L):
    p=Image.open(f't/{n}.jpg').resize((W,H));ImageDraw.Draw(p).text((8,8),n,fill='white');im.paste(p,(i%C*W,i//C*H))
im.save('~/w/out/cs.jpg')
P
