#!/bin/bash
# draft.sh JOBS S01 S02 ... : the real pictures. Pictures already on disk are skipped
cd "$(dirname "$0")"; J=$1; shift; printf '%s\n' "$@" | xargs -P $J -I{} sh -c '../../v/bin/python film.py draft --shot {} --res 960x540 --spp 4 --threads 1 >> ../log/d_{}.txt 2>&1'
