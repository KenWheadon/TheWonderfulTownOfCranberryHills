# board.sh ids... : test stills, three at once, one process per shot
cd /home/claude/w/i-saw-that; mkdir -p log; printf '%s\n' "$@" | xargs -P3 -I{} sh -c 'timeout 300 .venv/bin/python film/film.py board --shot {} --threads 2 > log/b_{}.log 2>&1 || echo FAIL {} $(grep -a "Error\|line" log/b_{}.log | tail -3)'
