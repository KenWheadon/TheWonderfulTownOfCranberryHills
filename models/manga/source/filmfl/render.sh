# render.sh PANEL.. : W workers (3); SC=.4 for a rough look. Each worker takes the next panel, inks it and goes on
cd ~/w; mkdir -p log roughfl artfl; printf '%s\n' "$@" | xargs -P${W:-3} -n${N:-4} sh -c 'L=log/fl_$1_$SC.log; .venv/bin/python filmfl/comic.py "$@" > $L 2>&1; grep -ah "^DONE\|^FAILED\|Error" $L; .venv/bin/python -W ignore filmfl/ink.py "$@" >> $L 2>&1' x
