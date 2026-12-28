# inks what is new in rough6 (SC=.4) or art6
cd ~/w; D=art6; [ -n "$SC" ] && D=rough6; N=$(for f in $D/*.npz; do i=$(basename $f .npz); [ $D/$i.png -nt $f ] || echo $i; done); [ -n "$N" ] && printf '%s\n' $N | xargs -P2 -n4 .venv/bin/python -W ignore film6/ink.py | tr '\n' ' '
