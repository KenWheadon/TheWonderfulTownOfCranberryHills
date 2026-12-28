cd ~/w
while pgrep -f "g4_b2.py batch" >/dev/null;do sleep 3;done
bash g4b.sh b2 7000
bash g4b.sh s13a 7000
bash g4b.sh s6 7000 fridge,look,pack,bean,trail
bash g4b.sh s5 9000
bash g4b.sh s6 7000
