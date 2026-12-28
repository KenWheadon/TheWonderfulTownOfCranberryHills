# render.sh PANEL.. : two workers; SC=.4 for a rough look
cd ~/w; mkdir -p log rough4 art4; I=0; A=(); B=(); for p in "$@"; do if ((I++%2)); then A+=($p); else B+=($p); fi; done
.venv/bin/python film4/comic.py "${A[@]}" > log/4wa$SC.log 2>&1 & .venv/bin/python film4/comic.py "${B[@]}" > log/4wb$SC.log 2>&1 & wait; grep -ah "^DONE\|^FAILED\|Error" log/4wa$SC.log log/4wb$SC.log
