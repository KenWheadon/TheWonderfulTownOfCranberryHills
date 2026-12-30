# strip.sh OUT COLS STEP SHOTS : what is rendered so far, every STEPth picture
O=$1; C=$2; ST=$3; shift 3; cd ~/w/out/preview; F=""; for s in "$@"; do F="$F $(ls $s/*.png | awk "NR%$ST==1")"; done; python3 - $O $C $F <<'P'
import sys; from PIL import Image,ImageDraw
o,c,*f=sys.argv[1:]; c=int(c); w,h=320,180; s=Image.new('RGB',(w*c,h*((len(f)+c-1)//c)))
for i,x in enumerate(f): s.paste(Image.open(x).convert('RGB').resize((w,h)),(i%c*w,i//c*h)); ImageDraw.Draw(s).text((i%c*w+4,i//c*h+3),x[:-4],fill=(255,0,90))
s.save(o,quality=85)
P
