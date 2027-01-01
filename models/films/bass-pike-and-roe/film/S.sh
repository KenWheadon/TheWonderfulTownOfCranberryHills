# S.sh SHOT STEP [WIDTH SPP] : a strip of one shot, every STEP-th picture, with fire -> st/SHOT.jpg
export NOTEX=1; cd ~/w; mkdir -p sx; rm -f sx/$1_*; v/bin/python strip.py $1 $2 ${3:-384} ${4:-3} 2>&1 | grep -E "Error|line [0-9]" | grep -v CUEW
