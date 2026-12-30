# sheet.sh OUT SHOTS : the storyboard stills of some shots, side by side
O=$1; shift; cd "$(dirname "$0")/../out/board"; python3 - $O "$@" <<'P'
import sys,glob; from PIL import Image,ImageDraw
o,*S=sys.argv[1:]; f=[x for s in S for x in sorted(glob.glob(s+'/*.png'))]; c=4; s=Image.new('RGB',(480*c,270*((len(f)+c-1)//c)))
for i,x in enumerate(f): s.paste(Image.open(x).convert('RGB').resize((480,270)),(i%c*480,i//c*270)); ImageDraw.Draw(s).text((i%c*480+4,i//c*270+3),x[:-4],fill=(255,0,90))
s.save(o,quality=88)
P
