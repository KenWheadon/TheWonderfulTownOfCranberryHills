# all.sh seconds : render the three scenes. Even frames first, then the odd frames that need.py says can't be made from their neighbours
cd ~/w; export NOTEX=1 TH=4 SPP=2; E=$((SECONDS+$1))
b(){ local L=$((E-SECONDS)); [ $L -gt 60 ] || exit; rm -rf $2/cl; FULL=$3 v/bin/python g5/batch.py $1 0 $L > $2/lb0.txt 2>&1; echo "$2 pass rc $? $(ls $2/ex/*.exr|wc -l) errors $(grep -c Traceback $2/lb0.txt)" >> all.log; }
n(){ local s=$1 d=$2; shift 2; printf '%s\n' "$@" | SCN_=~/w/$d xargs -P4 -n1 v/bin/python g5/need.py 28 > $d/need.txt 2>&1; [ $((E-SECONDS)) -gt 60 ] || exit; timeout $((E-SECONDS)) v/bin/python g5/fill.py $s $d > $d/fill.txt 2>&1; echo "$d $(tail -1 $d/fill.txt) $(ls $d/ex/*.exr|wc -l)" >> all.log; }
[ -e s7a/ready ] || { b g5/s7.py s7a est,hatch,swap,choir; n g5/s7.py s7a box1 pen melt; touch s7a/ready; }
[ -e s9/ready ] || { b g5/s9.py s9 none; n g5/s9.py s9 seam paws mine bite corner notice vision chase; touch s9/ready; }
[ -e s11/ready ] || { b g5/s11.py s11 none; n g5/s11.py s11 jaws eatme kids eye close walk lint cherry tear; touch s11/ready; }
