cd ~/w
v/bin/python film.py render 0 2 960 5 2 > r0 2>&1 &
v/bin/python film.py render 1 2 960 5 2 > r1 2>&1 &
wait
