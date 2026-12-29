# render.sh PANEL.. : four workers that take the next panel when they are free, then ink; SC=.4 for a rough look
cd ~/w; mkdir -p log rough12 art12; printf '%s\n' "$@" | xargs -P${J:-3} -n${N:-3} sh -c '.venv/bin/python film12/comic.py "$@" > log/12_$1_$SC.log 2>&1; grep -ah "^DONE\|^FAILED\|Error" log/12_$1_$SC.log' _
