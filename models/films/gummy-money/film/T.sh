#!/bin/bash
# T.sh width spp shots... : split test shots over 4 processes
cd ~/w; w=$1; s=$2; shift 2; export NOTEX=1; printf '%s\n' "$@" | tr ',' '\n' > /tmp/q; split -n r/4 /tmp/q /tmp/q_; for f in /tmp/q_*; do [ -s $f ] && ~/w/v/bin/python film.py test 1 $w $s $(paste -sd, $f) > /tmp/l_$(basename $f) 2>&1 & done; wait; cat /tmp/l_q_* | grep -vE "Warn|use_nodes|^Fra|Saved|^collar" | tail -${N:-30}; rm -f /tmp/q_*
