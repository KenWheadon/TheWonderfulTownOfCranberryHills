# render.sh PANEL.. : N workers (3) that take the next panel when they are free; SC=.4 for a rough look. The pictures with everybody in them need about 4 GB each
cd ~/w; mkdir -p log roughfb artfb; printf '%s\n' "$@" | xargs -P${N:-3} -n2 sh -c '.venv/bin/python filmfb/comic.py "$@" > log/fb_$1_$SC.log 2>&1; grep -ah "^DONE\|^FAILED\|Error" log/fb_$1_$SC.log' _
