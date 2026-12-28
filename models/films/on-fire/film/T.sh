timeout 280 ~/w/v/bin/python film.py test ${2:-640} 4 $1 2>&1 | grep -E "Error|line [0-9]" |grep -v CUEW; timeout 200 ~/w/v/bin/python fx.py still $(echo $1|tr ',@' ' _') 2>&1 | tail -3
