# setup.sh : chapter 19's workspace, from chapter 18's. Run it in this folder once ~/w/film18 exists (../film18/HANDOFF.md)
S=$(cd "$(dirname "$0")/.." && pwd); D=~/w/film19; [ -d $D ] || cp -r ~/w/film18 $D
for f in $S/film/*; do case $(basename $f) in film.py|panels.py|letters.py|*.sh|__pycache__) ;; *) cp $f $D/;; esac; done
cp $S/film17/shop.py $D/; cp $S/film18/film.py $D/film18b.py; cp $S/film18/scenes.py $D/scenes18.py; cp $S/film18/letters.py $D/letters18.py; cp $S/film19/*.py $S/film19/*.sh $S/film19/SCRIPT.md $D/
