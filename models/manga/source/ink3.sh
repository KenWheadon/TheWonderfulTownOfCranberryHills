# inks what is new in rough3 (SC=.4) or art3
cd ~/w; D=art3; [ -n "$SC" ] && D=rough3; N=$(for f in $D/*.npz; do i=$(basename $f .npz); [ $D/$i.png -nt $f ] || echo $i; done); [ -n "$N" ] && printf '%s\n' $N | xargs -P2 -n4 .venv/bin/python -W ignore film3/ink.py | tr '\n' ' '
