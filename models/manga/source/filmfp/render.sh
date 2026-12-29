# render.sh PANEL.. : two workers; SC=.4 for a rough look
cd ~/w; mkdir -p log roughfp artfp; I=0; A=(); B=(); for p in "$@"; do if ((I++%2)); then A+=($p); else B+=($p); fi; done
.venv/bin/python filmfp/comic.py "${A[@]}" > log/fpwa$SC.log 2>&1 & .venv/bin/python filmfp/comic.py "${B[@]}" > log/fpwb$SC.log 2>&1 & wait; grep -ah "^DONE\|^FAILED\|Error" log/fpwa$SC.log log/fpwb$SC.log
