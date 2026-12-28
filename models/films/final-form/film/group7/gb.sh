# gb.sh seconds film.py : one resumable round with 4 workers
cd ~/w; rm -rf cl; export NOTEX=1; for i in 0 1 2 3; do v/bin/python g7batch.py $i $1 $2 > lb$i.txt 2>&1 & done; wait; grep -h -A9 Traceback lb?.txt; ls ex/*.exr 2>/dev/null | wc -l
