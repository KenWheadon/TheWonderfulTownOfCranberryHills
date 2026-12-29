cd ~/w; printf '%s\n' "$@" | xargs -P4 -n3 .venv/bin/python -W ignore film8/ink.py >/dev/null
