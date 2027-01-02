"""The shot list of Tracksuit Suits, and when every shot starts"""
import os
AD=os.environ.get('AD','dco')
from importlib import import_module
SHOTS=import_module('shots_'+AD).SHOTS
START={}; TOTAL=0.
for x in SHOTS: START[x['id']]=TOTAL; TOTAL+=round(x['s']*24)/24
if __name__=='__main__': print(AD,len(SHOTS),TOTAL); [print(x['id'],x['name'],x['s']) for x in SHOTS]
