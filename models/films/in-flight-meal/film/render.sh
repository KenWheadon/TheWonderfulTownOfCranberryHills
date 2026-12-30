# render.sh EVERY FIRST MODE PROCS SHOTS... (resumes; pictures on disk are kept)
EV=$1; FI=$2; MO=$3; PR=$4; shift 4; cd ~/w/film; rm -f ../log/r_*.bad
printf "%s\n" "$@" | xargs -P $PR -I{} sh -c "../venv/bin/python film.py $MO --shot {} --every $EV --first $FI --threads 1 > ../log/r_{}.log 2>&1 || touch ../log/r_{}.bad"
echo done > ../log/render.done
