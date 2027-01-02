"""The shot list of Bear Trap, and when every shot starts"""
AD="trap"
import bpy
from shots_trap import *
START={}; TOTAL=0.
for x in SHOTS: START[x['id']]=TOTAL; TOTAL+=round(x['s']*24)/24
if __name__=='__main__': print(AD,len(SHOTS),TOTAL); [print(x['id'],x['name'],x['s']) for x in SHOTS]
