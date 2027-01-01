# render.sh PANEL.. : W workers (3); SC=.4 for a rough look. Each worker takes the next panel, inks it and goes on
cd ~/w; mkdir -p log rough27 art27 t; printf '%s\n' "$@" | xargs -P${W:-3} -n${N:-4} sh -c 'L=log/27_$1_$SC.log; .venv/bin/python film27/comic.py "$@" > $L 2>&1; grep -ah "^DONE\|^FAILED\|Error" $L; .venv/bin/python -W ignore film27/ink.py "$@" >> $L 2>&1' x
