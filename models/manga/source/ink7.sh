# inks what is new in rough7 (SC=.4) or art7
cd ~/w; D=art7; [ -n "$SC" ] && D=rough7; N=$(for f in $D/*.npz; do i=$(basename $f .npz); [ $D/$i.png -nt $f ] || echo $i; done); [ -n "$N" ] && printf '%s\n' $N | xargs -P2 -n4 .venv/bin/python -W ignore film7/ink.py | tr '\n' ' '
