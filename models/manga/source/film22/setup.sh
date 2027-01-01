# setup.sh : chapter 22's workspace, from chapter 21's. Run it in this folder once ~/w/film21 exists (../film21/HANDOFF.md)
S=$(cd "$(dirname "$0")/.." && pwd); D=~/w/film22; [ -d $D ] || cp -r ~/w/film21 $D
for f in $S/film/*; do case $(basename $f) in film.py|panels.py|letters.py|*.sh|__pycache__) ;; *) cp $f $D/;; esac; done
cp $S/film17/shop.py $D/; cp $S/film18/film.py $D/film18b.py; cp $S/film18/scenes.py $D/scenes18.py; cp $S/film18/letters.py $D/letters18.py; cp $S/film19/store.py $S/film19/crew.py $S/film20/bank20.py $S/film21/jobs21.py $D/
for n in 19 20 21; do for f in film scenes letters; do cp $S/film$n/$f.py $D/${f}${n}b.py; done; done
cp $S/../../films/gummy-hoard/film/crab.py $D/
cp $S/film22/*.py $S/film22/*.sh $S/film22/SCRIPT.md $D/
