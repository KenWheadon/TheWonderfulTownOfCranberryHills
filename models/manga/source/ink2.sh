# inks what is new in art2 (two at a time)
cd ~/w; N=$(for f in art2/*.npz; do i=$(basename $f .npz); [ art2/$i.png -nt $f ] || echo $i; done); [ -n "$N" ] && printf '%s\n' $N | xargs -P2 -n4 .venv/bin/python -W ignore film2/ink.py | tr '\n' ' '
