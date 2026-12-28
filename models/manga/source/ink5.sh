# inks what is new in rough5 (SC=.4) or art5
cd ~/w; D=art5; [ -n "$SC" ] && D=rough5; N=$(for f in $D/*.npz; do i=$(basename $f .npz); [ $D/$i.png -nt $f ] || echo $i; done); [ -n "$N" ] && printf '%s\n' $N | xargs -P2 -n4 .venv/bin/python -W ignore film5/ink.py | tr '\n' ' '
