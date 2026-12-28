#!/bin/bash
# tt.sh name shots : two half-width test renders at once, then a contact sheet
IFS=, read -ra A <<< "$2"; n=${#A[@]}; h=$(((n+1)/2)); j(){ local IFS=,; echo "$*"; }
v/bin/python film.py test 2 640 4 $(j "${A[@]:0:h}") > o1.txt 2>&1 &
[ $n -gt 1 ] && v/bin/python film.py test 2 640 4 $(j "${A[@]:h}") > o2.txt 2>&1
wait; grep -h -A9 "Traceback\|Error:" o1.txt o2.txt; v/bin/python sheet.py $1 $(printf '%s\n' "${A[@]}" | tr '@' '_')
