#!/bin/bash
# T.sh width spp shots@sec,... : test pictures in two processes
cd ~/w; export NOTEX=${TEXW:-1}; [ "$NOTEX" = 0 ] && unset NOTEX; IFS=, read -ra A <<< "$3"; n=${#A[@]}; h=$(( (n+1)/2 )); a=$(IFS=,; echo "${A[*]:0:h}"); b=$(IFS=,; echo "${A[*]:h}")
v/bin/python film.py test $1 $2 "$a" 2>&1 | grep -v "Saved\|^collar\|WARN\|^OK\|^hem" & [ -n "$b" ] && v/bin/python film.py test $1 $2 "$b" 2>&1 | grep -v "Saved\|^collar\|WARN\|^OK\|^hem" & wait
