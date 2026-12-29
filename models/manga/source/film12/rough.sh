# rough.sh OUT.jpg PANEL.. : renders, inks and shows rough panels on one sheet
export SC=.4 FORCE=1; o=$1; shift; cd ~/w; J=4 N=1 bash film12/render.sh "$@" | grep -v "^DONE"; bash film12/inkall.sh "$@"; .venv/bin/python film12/contact.py $o "$@"
