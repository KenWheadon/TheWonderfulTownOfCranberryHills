#!/bin/bash
# run.sh JOBFILE : renders each line "id|film code folder|build code|pose.py options" that has no picture yet
export WS=${WS:-$HOME/cranberry-ws} PY=${PY:-python3} HERE=$(cd "$(dirname "$0")" && pwd) OUT=$(realpath -m ${OUT:-out}); mkdir -p $OUT
while IFS='|' read -r id dir code args; do
  [ -z "$id" ] && continue; [[ "$id" == \#* ]] && continue
  [ -s ${OUT:-out}/$id.png ] && continue
  echo "$id|$dir|$code|$args"
done < "$1" | xargs -P 3 -d '\n' -I{} bash -c 'IFS="|" read -r id dir code args <<< "{}"; cd $WS/$dir && timeout 600 $PY $HERE/pose.py ${OUT:-out}/$id.png "$code" $args > ${OUT:-out}/log_$id.txt 2>&1; echo "$id $(tail -1 ${OUT:-out}/log_$id.txt)"'
