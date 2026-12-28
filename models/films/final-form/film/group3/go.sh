cd ~/w; rm -rf cl2; export NOTEX=1; for i in 0; do QW=$i setsid nohup v/bin/python batch2.py > lc$i.txt 2>&1 < /dev/null & done
