# gq.sh width jobs0 [jobs1] : send test frames to the running servers, then fx and a sheet at /tmp/o.jpg
cd ~/w;W=$1;shift;i=0;for q in "$@";do rm -f g7/job_$i.done;echo "$W $q">g7/job_$i.t;mv g7/job_$i.t g7/job_$i.go;i=$((i+1));done
i=0;for q in "$@";do for k in $(seq 1 1300);do [ -e g7/job_$i.done ]&&break;sleep .2;done;cat g7/job_$i.log;i=$((i+1));done
n=$(echo "$@"|tr ', ' '\n\n'|sed '/@/!s/$/@0.5/'|tr '@' '_');echo $n|tr ' ' '\n'|xargs -P3 -n2 v/bin/python fx.py still 2>&1|tail -3;v/bin/python sheet.py /tmp/o.jpg $n
