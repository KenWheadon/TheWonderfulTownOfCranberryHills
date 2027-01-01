# setup.sh : chapter 23's workspace, from chapter 22's. Run it in this folder once ~/w/film22 exists (../film22/HANDOFF.md)
S=$(cd "$(dirname "$0")/.." && pwd); D=~/w/film23; [ -d $D ] || cp -r ~/w/film22 $D
for f in $S/film/*; do case $(basename $f) in film.py|panels.py|letters.py|*.sh|__pycache__) ;; *) cp $f $D/;; esac; done
cp $S/film17/shop.py $D/; cp $S/film18/film.py $D/film18b.py; cp $S/film18/scenes.py $D/scenes18.py; cp $S/film18/letters.py $D/letters18.py; cp $S/film19/store.py $S/film19/crew.py $S/film20/bank20.py $S/film21/jobs21.py $S/film22/grill22.py $S/film13/town.py $D/
for n in 19 20 21 22; do for f in film scenes letters; do cp $S/film$n/$f.py $D/${f}${n}b.py; done; done
cp $S/../../films/gummy-hoard/film/crab.py $D/
cp $S/film23/*.py $S/film23/*.sh $S/film23/SCRIPT.md $D/
