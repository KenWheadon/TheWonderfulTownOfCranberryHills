# setup.sh : chapter 21's workspace, from chapter 20's. Run it in this folder once ~/w/film20 exists (../film20/HANDOFF.md)
S=$(cd "$(dirname "$0")/.." && pwd); D=~/w/film21; [ -d $D ] || cp -r ~/w/film20 $D
for f in $S/film/*; do case $(basename $f) in film.py|panels.py|letters.py|*.sh|__pycache__) ;; *) cp $f $D/;; esac; done
cp $S/film17/shop.py $D/; cp $S/film18/film.py $D/film18b.py; cp $S/film18/scenes.py $D/scenes18.py; cp $S/film18/letters.py $D/letters18.py; cp $S/film19/store.py $S/film19/crew.py $S/film20/bank20.py $D/
for f in film scenes letters; do cp $S/film19/$f.py $D/${f}19b.py; cp $S/film20/$f.py $D/${f}20b.py; done
cp $S/../../films/business-is-good/film/snail.py $D/; cp $S/../../films/business-is-good/film/loot.py $D/stolen.py
cp $S/film21/*.py $S/film21/*.sh $S/film21/SCRIPT.md $D/
