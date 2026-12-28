# b.sh script scene seconds
cd ~/w; mkdir -p $2; rm -rf $2/cl; export NOTEX=1; for i in 0 1 2 3; do v/bin/python g5/batch.py $1 $i $3 > $2/lb$i.txt 2>&1 & done; wait; grep -h -A9 Traceback $2/lb?.txt; ls $2/ex/*.exr | wc -l
