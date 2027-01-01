# setup.sh : chapter 24's workspace, from chapter 23's. Run it in this folder once ~/w/film23 exists (../film23/HANDOFF.md)
S=$(cd "$(dirname "$0")/.." && pwd); D=~/w/film24; [ -d $D ] || cp -r ~/w/film23 $D
for f in $S/film/*; do case $(basename $f) in film.py|panels.py|letters.py|*.sh|__pycache__) ;; *) cp $f $D/;; esac; done
cp $S/film17/shop.py $D/; cp $S/film18/film.py $D/film18b.py; cp $S/film18/scenes.py $D/scenes18.py; cp $S/film18/letters.py $D/letters18.py; cp $S/film19/store.py $S/film19/crew.py $S/film20/bank20.py $S/film21/jobs21.py $S/film22/grill22.py $S/film23/form23.py $S/film13/town.py $S/filmfp/pasta.py $D/
for n in 19 20 21 22 23; do for f in film scenes letters; do cp $S/film$n/$f.py $D/${f}${n}b.py; done; done
cp $S/../../films/gummy-hoard/film/crab.py $D/; cp $S/../../films/fresh-pasta/film/shrimp.py $D/shrimp_fp.py; sed -i "s/shrimp as S, opinion/shrimp_fp as S, opinion/" $D/pasta.py      # his mom is dressed by the shrimp.py of her own film
cp $S/film24/*.py $S/film24/*.sh $S/film24/SCRIPT.md $D/
