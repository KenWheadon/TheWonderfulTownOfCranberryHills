# inks what is new in rough4 (SC=.4) or art4
cd ~/w; D=art4; [ -n "$SC" ] && D=rough4; N=$(for f in $D/*.npz; do i=$(basename $f .npz); [ $D/$i.png -nt $f ] || echo $i; done); [ -n "$N" ] && printf '%s\n' $N | xargs -P2 -n4 .venv/bin/python -W ignore film4/ink.py | tr '\n' ' '
