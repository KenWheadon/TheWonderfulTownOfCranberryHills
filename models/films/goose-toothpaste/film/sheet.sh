# sheet.sh out cols img...
o=$1;c=$2;shift 2;~/w/v/bin/python - "$o" "$c" "$@" <<'P' 2>/dev/null || ../v/bin/python - "$o" "$c" "$@" <<'Q'
raise SystemExit(1)
P
import sys;from PIL import Image
o,c,*f=sys.argv[1:];c=int(c);I=[Image.open(x).convert('RGB').resize((800,450)) for x in f];r=-(-len(I)//c);S=Image.new('RGB',(800*c,450*r))
for i,m in enumerate(I):S.paste(m,(i%c*800,i//c*450))
S.save(o,quality=88)
Q
