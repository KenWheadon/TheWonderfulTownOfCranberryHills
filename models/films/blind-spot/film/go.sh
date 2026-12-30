#!/bin/bash
# render every shot in two processes: go.sh WIDTH SAMPLES
cd ~/w; export NOTEX=1
A="walk rev door glass desk reason two food noticed beans chart1 e1 chart2 e2 chart3 diag"; B="end pov4 spill run pov3 pov2 guy close pov1 roll salty eat shoes work drop hold"
v/bin/python film.py render $1 $2 2 $A > ra.log 2>&1 & v/bin/python film.py render $1 $2 2 $B > rb.log 2>&1 & wait
