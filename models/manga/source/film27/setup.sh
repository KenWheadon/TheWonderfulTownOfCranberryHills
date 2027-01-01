# setup.sh : chapter 27's workspace, from chapter 26's. Run it in this folder once ~/w/film26 exists (../film26/HANDOFF.md)
S=$(cd "$(dirname "$0")/.." && pwd); D=~/w/film27; [ -d $D ] || cp -r ~/w/film26 $D
for f in $S/film/*; do case $(basename $f) in film.py|panels.py|letters.py|*.sh|__pycache__) ;; *) cp $f $D/;; esac; done
cp $S/film17/shop.py $S/film24/family24.py $S/film25/sale25.py $S/film26/open26.py $D/
for f in film scenes letters; do cp $S/film26/$f.py $D/${f}26b.py; done
cp $S/film27/*.py $S/film27/*.sh $S/film27/SCRIPT.md $D/
