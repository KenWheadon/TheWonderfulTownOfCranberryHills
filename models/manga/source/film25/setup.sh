# setup.sh : chapter 25's workspace, from chapter 24's. Run it in this folder once ~/w/film24 exists (../film24/HANDOFF.md)
S=$(cd "$(dirname "$0")/.." && pwd); D=~/w/film25; [ -d $D ] || cp -r ~/w/film24 $D
for f in $S/film/*; do case $(basename $f) in film.py|panels.py|letters.py|*.sh|__pycache__) ;; *) cp $f $D/;; esac; done
cp $S/film17/shop.py $S/film24/family24.py $D/
for f in film scenes letters; do cp $S/film24/$f.py $D/${f}24b.py; done
cp $S/film25/*.py $S/film25/*.sh $S/film25/SCRIPT.md $D/
