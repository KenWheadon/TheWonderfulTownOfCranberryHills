cd ~/w/s; for i in 0 1 2 3;do setsid nohup ../v/bin/python film.py batch $i 9000 > ../lb$i.txt 2>&1 & done
