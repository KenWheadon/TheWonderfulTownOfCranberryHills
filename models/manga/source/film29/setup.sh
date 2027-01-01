# setup.sh : chapter 29's workspace, from chapter 28's. Run it in this folder once ~/w/film28 exists (../film28/HANDOFF.md)
S=$(cd "$(dirname "$0")/.." && pwd); D=~/w/film29; [ -d $D ] || cp -r ~/w/film28 $D
for f in $S/film/*; do case $(basename $f) in film.py|panels.py|letters.py|*.sh|__pycache__) ;; *) cp $f $D/;; esac; done
cp $S/film17/shop.py $S/film24/family24.py $S/film25/sale25.py $S/film26/open26.py $S/film27/mother27.py $S/film28/biz28.py $S/film14/frogid.py $D/
for f in frogs folk; do [ -f $D/$f.py ] || cp $S/../../films/business-is-good/film/$f.py $D/; done
for f in film scenes letters; do cp $S/film28/$f.py $D/${f}28b.py; done
cp $S/film29/*.py $S/film29/*.sh $S/film29/SCRIPT.md $D/
