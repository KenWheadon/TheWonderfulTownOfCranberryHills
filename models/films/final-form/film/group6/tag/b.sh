cd ~/w/sm; rm -rf cl; export NOTEX=1; for i in 0 1 2 3; do ~/w/v/bin/python batch.py $i $1 > lb$i.txt 2>&1 & done; wait; grep -h -A9 Traceback lb?.txt; ls ex/*.exr | wc -l
