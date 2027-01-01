# render.sh PANEL.. : W workers (3); SC=.4 for a rough look. Each worker takes the next panel, inks it and goes on
cd ~/w; mkdir -p log rough28 art28 t; printf '%s\n' "$@" | xargs -P${W:-3} -n${N:-4} sh -c 'L=log/28_$1_$SC.log; .venv/bin/python film28/comic.py "$@" > $L 2>&1; grep -ah "^DONE\|^FAILED\|Error" $L; .venv/bin/python -W ignore film28/ink.py "$@" >> $L 2>&1' x
