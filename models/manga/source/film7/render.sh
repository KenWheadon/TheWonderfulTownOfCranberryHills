# render.sh PANEL.. : three workers that take the next panel when they are free; SC=.4 for a rough look
cd ~/w; mkdir -p log rough7 art7; printf '%s\n' "$@" | xargs -P3 -n${N:-4} sh -c '.venv/bin/python film7/comic.py "$@" > log/7_$1_$SC.log 2>&1; grep -ah "^DONE\|^FAILED\|Error" log/7_$1_$SC.log' _
