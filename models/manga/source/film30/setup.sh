# setup.sh : chapter 30's workspace, from chapter 29's. Run it in this folder once ~/w/film29 exists (../film29/HANDOFF.md)
S=$(cd "$(dirname "$0")/.." && pwd); D=~/w/film30; [ -d $D ] || cp -r ~/w/film29 $D
for f in $S/film/*; do case $(basename $f) in film.py|panels.py|letters.py|*.sh|__pycache__) ;; *) cp $f $D/;; esac; done
cp $S/film17/shop.py $S/film24/family24.py $S/film25/sale25.py $S/film26/open26.py $S/film27/mother27.py $S/film28/biz28.py $S/film29/cook29.py $S/film14/frogid.py $D/
for f in film scenes letters; do cp $S/film29/$f.py $D/${f}29b.py; done
cp $S/film30/*.py $S/film30/*.sh $S/film30/SCRIPT.md $D/
for f in frogs folk; do [ -f $D/$f.py ] || cp $S/../../films/business-is-good/film/$f.py $D/; done
