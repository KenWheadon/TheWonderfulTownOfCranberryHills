# render.sh PANEL.. : two workers; SC=.4 for a rough look
cd ~/w; mkdir -p log rough5 art5; I=0; A=(); B=(); for p in "$@"; do if ((I++%2)); then A+=($p); else B+=($p); fi; done
.venv/bin/python film5/comic.py "${A[@]}" > log/5wa$SC.log 2>&1 & .venv/bin/python film5/comic.py "${B[@]}" > log/5wb$SC.log 2>&1 & wait; grep -ah "^DONE\|^FAILED\|Error" log/5wa$SC.log log/5wb$SC.log
