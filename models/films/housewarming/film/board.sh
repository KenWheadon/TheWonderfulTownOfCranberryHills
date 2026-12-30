#!/bin/bash
# board.sh S01 S02 ... : the storyboard pictures of these shots, three at once
cd "$(dirname "$0")"; export RENDER=1; mkdir -p ../log
printf '%s\n' "$@" | xargs -P3 -I{} sh -c "rm -rf ../out/board/{}; python film.py board --shot {} > ../log/b_{}.txt 2>&1 || echo FAIL {}; tail -1 ../log/b_{}.txt"
