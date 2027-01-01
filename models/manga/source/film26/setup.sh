# setup.sh : chapter 26's workspace, from chapter 25's. Run it in this folder once ~/w/film25 exists (../film25/HANDOFF.md)
S=$(cd "$(dirname "$0")/.." && pwd); D=~/w/film26; [ -d $D ] || cp -r ~/w/film25 $D
for f in $S/film/*; do case $(basename $f) in film.py|panels.py|letters.py|*.sh|__pycache__) ;; *) cp $f $D/;; esac; done
cp $S/film17/shop.py $S/film24/family24.py $S/film25/sale25.py $D/
for f in film scenes letters; do cp $S/film25/$f.py $D/${f}25b.py; done
cp $S/film26/*.py $S/film26/*.sh $S/film26/SCRIPT.md $D/
