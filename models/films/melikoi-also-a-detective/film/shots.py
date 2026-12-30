"""The shot list of Melikoi, Also a Detective, and when every shot starts"""
AD='mel'
from shots_mel import *
START={}; TOTAL=0.
for x in SHOTS: START[x['id']]=TOTAL; TOTAL+=round(x['s']*24)/24
if __name__=='__main__': print(AD,len(SHOTS),TOTAL); [print(x['id'],x['name'],x['s']) for x in SHOTS]
