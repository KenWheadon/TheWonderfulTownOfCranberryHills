# inks what is new in rough9 (SC=.4) or art9
cd ~/w; D=art9; [ -n "$SC" ] && D=rough9; N=$(for f in $D/*.npz; do i=$(basename $f .npz); [ $D/$i.png -nt $f ] || echo $i; done); [ -n "$N" ] && printf '%s\n' $N | xargs -P2 -n4 .venv/bin/python -W ignore film9/ink.py | tr '\n' ' '
