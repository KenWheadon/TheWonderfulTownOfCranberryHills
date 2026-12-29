cd ~/w; printf '%s\n' "$@" | xargs -P4 -n2 .venv/bin/python -W ignore film12/ink.py >/dev/null
