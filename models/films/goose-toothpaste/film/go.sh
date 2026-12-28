cd ~/w/s; for i in 0 1;do nohup ../v/bin/python film.py batch $i $1 > ../lb$i.txt 2>&1 & done
