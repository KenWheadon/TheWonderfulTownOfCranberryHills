# setup.sh : makes ~/w/filmfl out of a finished ~/w/film15 (see film15/HANDOFF.md) and this folder
S=$(cd "$(dirname "$0")" && pwd); mkdir -p ~/w/filmfl; cd ~/w/filmfl
for f in ../film15/*; do n=$(basename $f); [ -d $f ] && [ $n != __pycache__ ] && ln -sfn $(readlink -f $f) $n; [ -f $f ] && cp -L $f $n; done; rm -f book_panels.py
cp $S/../film/{comic,ink,page,trim,melt,spag,pack}.py .; cp $S/*.py $S/render.sh .
