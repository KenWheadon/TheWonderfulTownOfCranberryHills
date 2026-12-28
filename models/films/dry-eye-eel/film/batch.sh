#!/bin/bash
cd ~/w; export NOTEX=1; for i in 0 1 2 3; do ~/w/v/bin/python batch.py $i 4 ${1:-585} > b$i.txt 2>&1 & done; wait; grep -h -A8 Traceback b?.txt; ls fr | wc -l; date +%T
