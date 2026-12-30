#!/bin/bash
# tests.sh JOBS EVERY S01 S02 ... : the movement, small and rough, every few pictures
cd "$(dirname "$0")"; J=$1; E=$2; shift 2; printf '%s\n' "$@" | xargs -P $J -I{} sh -c '../../v/bin/python film.py test --shot {} --every '$E' --res 384x216 --spp 2 --threads 1 > ../log/t_{}.txt 2>&1'
