#!/bin/bash
# prev.sh SHOTS... : small fast pictures, 8 a second, to check movement
cd "$(dirname "$0")"; one(){ s=$1; at=$(../venv/bin/python -c "
import bpy,shots
s=[x for x in shots.SHOTS if x['id']=='$s'][0]; print(','.join('%.4f'%(k/8) for k in range(int(s['s']*8))))"); rm -rf ../t/prev/draft/$s; ../venv/bin/python film.py draft --shot $s --at $at --res 384x216 --spp 2 --threads 2 --out ../t/prev >../t/log/p_$s.txt 2>&1; grep -E "Error|error:" ../t/log/p_$s.txt|tail -2; }; export -f one
printf '%s\n' "$@" | xargs -P 3 -I{} bash -c 'one {}'; echo done
