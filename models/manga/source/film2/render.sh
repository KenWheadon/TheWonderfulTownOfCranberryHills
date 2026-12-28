# render.sh PANEL.. : two workers; SC=.4 for a rough look
cd ~/w; mkdir -p log rough2 art2; I=0; A=(); B=(); for p in "$@"; do if ((I++%2)); then A+=($p); else B+=($p); fi; done
.venv/bin/python film2/comic.py "${A[@]}" > log/2wa$SC.log 2>&1 & .venv/bin/python film2/comic.py "${B[@]}" > log/2wb$SC.log 2>&1 & wait; grep -ah "^DONE\|^FAILED\|Error" log/2wa$SC.log log/2wb$SC.log
