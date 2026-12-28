# gs.sh width shot@u,shot@u ... : each argument is its own process and may only hold shots of one shot name set; WHO worked out from the names
cd ~/w;W=$1;shift
for g in "$@"; do w=$(~/w/v/bin/python - "$g" <<'P'
import re,sys
s=open('~/w/g7shots.py').read();r=set()
for q in sys.argv[1].split(','):
    m=re.search(r"\('%s',[\d.]+,\w+,'([^']*)'\)"%q.split('@')[0],s);r|=set(m.group(1).split(',')) if m else set()
print(','.join(sorted(x for x in r if x)) or 'X')
P
); n=$(echo $g|tr ',' '\n'|sed '/@/!s/$/@0.5/'|tr '@' '_'|tr '\n' ' ');(WHO=$w NOTEX=1 v/bin/python g7s.py test $W 3 $g 2>&1 | grep -E "Error|line [0-9]|^OK" | grep -v "CUEW\|Deprec"; v/bin/python fx.py still $n 2>&1|tail -3) & done; wait
