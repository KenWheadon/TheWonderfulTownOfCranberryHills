cd ~/w; printf '%s\n' "$@" | xargs -P4 -n3 .venv/bin/python -W ignore filmfp/ink.py >/dev/null
