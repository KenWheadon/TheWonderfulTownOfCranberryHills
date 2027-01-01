# setup.sh : chapter 20's workspace, from chapter 19's. Run it in this folder once ~/w/film19 exists (../film19/HANDOFF.md)
S=$(cd "$(dirname "$0")/.." && pwd); D=~/w/film20; [ -d $D ] || cp -r ~/w/film19 $D
for f in $S/film/*; do case $(basename $f) in film.py|panels.py|letters.py|*.sh|__pycache__) ;; *) cp $f $D/;; esac; done
cp $S/film17/shop.py $D/; cp $S/film18/film.py $D/film18b.py; cp $S/film18/scenes.py $D/scenes18.py; cp $S/film18/letters.py $D/letters18.py; cp $S/film19/store.py $S/film19/crew.py $D/
for f in film scenes letters; do cp $S/film19/$f.py $D/${f}19b.py; done; cp $S/film20/*.py $S/film20/*.sh $S/film20/SCRIPT.md $D/
