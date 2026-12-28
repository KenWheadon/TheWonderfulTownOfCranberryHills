cd ~/w/film
run(){ ~/w/venv/bin/python film2.py board --shot $1 --threads 2 2>&1 | grep -vE "INFO|Saved|Deprec|use_nodes|^$"; }
(run $1 & run $2 ; wait)
