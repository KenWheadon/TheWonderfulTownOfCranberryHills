# render.sh PANEL.. : two workers; SC=.4 for a rough look
cd ~/w; mkdir -p log rough art; I=0; A=(); B=(); for p in "$@"; do if ((I++%2)); then A+=($p); else B+=($p); fi; done
.venv/bin/python film/comic.py "${A[@]}" > log/wa$SC.log 2>&1 & .venv/bin/python film/comic.py "${B[@]}" > log/wb$SC.log 2>&1 & wait; grep -ah "^DONE\|^FAILED\|Error" log/wa$SC.log log/wb$SC.log
