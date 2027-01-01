# setup.sh : chapter 28's workspace, from chapter 27's. Run it in this folder once ~/w/film27 exists (../film27/HANDOFF.md)
S=$(cd "$(dirname "$0")/.." && pwd); D=~/w/film28; [ -d $D ] || cp -r ~/w/film27 $D
for f in $S/film/*; do case $(basename $f) in film.py|panels.py|letters.py|*.sh|__pycache__) ;; *) cp $f $D/;; esac; done
cp $S/film17/shop.py $S/film24/family24.py $S/film25/sale25.py $S/film26/open26.py $S/film27/mother27.py $D/
for f in film scenes letters; do cp $S/film27/$f.py $D/${f}27b.py; done
cp $S/film28/*.py $S/film28/*.sh $S/film28/SCRIPT.md $D/
