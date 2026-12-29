# D=folder board.sh ids... : test stills, three at once, one process per shot
cd ~/w; mkdir -p log; export D R; printf '%s\n' "$@" | xargs -P3 -I{} sh -c 'timeout 300 python3 film/film.py board --out ${D:-~/w/b1} --shot {} --res ${R:-480x270} --threads 2 > log/b_{}.log 2>&1 || echo FAIL {} $(grep -a "Error\|line" log/b_{}.log | tail -3)'
