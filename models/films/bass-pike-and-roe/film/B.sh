# B.sh WIDTH shot@sec ... : single moments, with fire
export NOTEX=1; cd ~/w; W=$1; shift; printf '%s\n' "$@" | xargs -P 3 -n ${N:-3} sh -c 'v/bin/python bps.py test '$W' ${SPP:-6} $(echo $@|tr " " ",") 2>&1 | grep -E "Error|line [0-9]" | grep -v CUEW; v/bin/python fx.py still $(echo $@|tr "@" "_") 2>&1 | tail -2' x
