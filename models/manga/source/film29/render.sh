# render.sh PANEL.. : W workers (3); SC=.4 for a rough look. Each worker takes the next panel, inks it and goes on
cd ~/w; mkdir -p log rough29 art29 t; printf '%s\n' "$@" | xargs -P${W:-3} -n${N:-4} sh -c 'L=log/29_$1_$SC.log; .venv/bin/python film29/comic.py "$@" > $L 2>&1; grep -ah "^DONE\|^FAILED\|Error" $L; .venv/bin/python -W ignore film29/ink.py "$@" >> $L 2>&1' x
