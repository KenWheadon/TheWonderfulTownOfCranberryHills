# g4t.sh SCENE width spp shot@sec ... : 4 processes, then contact sheet
cd ~/w;S=$1;W=$2;P=$3;shift 3;export NOTEX=1;rm -f /tmp/g4q_*;N=()
printf '%s\n' "$@" | split -n r/4 - /tmp/g4q_
for f in /tmp/g4q_*;do [ -s $f ] && v/bin/python g4_$S.py test $W $P $(paste -sd, $f) > /tmp/l_$(basename $f) 2>&1 & done;wait
cat /tmp/l_g4q_* | grep -E "Error|line [0-9]|^OK|TOTAL" | sort | uniq;for q in "$@";do N+=("$(echo $q|tr '@' '_')");done;v/bin/python g4grade.py $S test "${N[@]}" 2>&1 | tail -4
