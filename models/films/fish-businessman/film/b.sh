cd ~/w; for i in 0 1 2 3; do v/bin/python batch.py $i 4 575 > logb_$i.txt 2>&1 & done; wait
grep -hE "Error" logb_*.txt | grep -v CUEW | head -3; echo fr $(ls fr | wc -l) cool $(ls fr2 | wc -l)
