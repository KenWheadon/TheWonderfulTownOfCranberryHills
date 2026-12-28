#!/bin/bash
# chunk.sh : draft render, three shots at once; safe to stop and start again
cd ~/w; grep -o "id='S[0-9]*'" film/shots.py | cut -d"'" -f2 | grep -v "${SKIP:-none}" | xargs -P3 -I{} sh -c 'venv/bin/python film/film.py draft --shot {} --threads 2 >> log/d_{}.log 2>&1 || echo {} >> log/fail.txt'; echo DONE
