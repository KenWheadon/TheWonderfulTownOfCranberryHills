# chunk.sh : every picture that is missing, three shots at once; safe to stop and start again
cd ~/w; mkdir -p log; printf '%s\n' ${SHOTS:-S04 S01 S02 S05 S03} | xargs -P${JOBS:-3} -I{} sh -c 'python3 film/film.py draft --shot {} --threads ${THREADS:-2} >> log/d_{}.log 2>&1 || echo {} >> log/fail.txt'
