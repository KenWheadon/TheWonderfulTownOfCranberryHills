# t.sh S57:1,3,6 ... : several moments of a shot
cd ~/w; printf '%s\n' "$@" | xargs -P3 -I{} sh -c 'x={}; timeout 170 .venv/bin/python film/film.py board --shot ${x%%:*} --at ${x##*:} --out ~/w/tt --threads 2 > log/t_${x%%:*}.log 2>&1 || echo FAIL {} $(grep -a "Error\|line" log/t_${x%%:*}.log | tail -3)'
