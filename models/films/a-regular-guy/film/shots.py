"""A REGULAR GUY, a commercial. 24 pictures a second, metres and seconds. The kitchen and the pickles are in pk.py, the man in reg.py, the staging in pk_acts.py (one function per shot, with the shot's name).
r the regular guy, n Nelson. `sub` is what is said, `sup` the big words: (from, to, words, style)."""
import math
import bpy
from mathutils import Vector
from motion import curve, smooth
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi; S=smooth
def ev(v,t): return v(t) if callable(v) else v if isinstance(v,(int,float)) else curve(v,t) if isinstance(v[0],(list,tuple)) else v
SHOTS=[
 dict(id='S01',s=3.0,board=[1.9],size='Medium',name='I eat pickles',vo=[('r1',.30)],sub="I live in the sewer. And I eat pickles.",sup=[(1.55,3.0,'I EAT PICKLES','top')],what="The lid flies off and up he comes, arms wide, delighted. Behind him Nelson is carrying his shopping home. There is a jar of pickles in the bag."),
 dict(id='S02',s=2.65,board=[1.3],size='Close-up',name='Your house',vo=[('r2',.08)],sub="I'll come to your house and I'll eat your pickles.",sup=[(.25,2.65,'AT YOUR HOUSE','top')],what="He leans right into the camera. Behind him Nelson has stopped dead on his own path."),
 dict(id='S03',s=3.5,board=[1.5],size='Medium',name='The door',vo=[('r3',.12)],sub="It doesn't cost anything! Just leave the door open.",sup=[(.2,2.1,'FREE!','top')],what="He holds Nelson's front door for him, like a good neighbour. Nelson pulls it shut."),
 dict(id='S04',s=3.3,board=[.75,2.6],size='Wide',name="Or don't",vo=[('r4',2.05)],sub="Or don't.",sup=[],what=["SOUND: clack, clack, clack, clack, clack. Five bolts.","The sink gurgles. He comes up out of the drain."]),
 dict(id='S05',s=2.4,board=[1.3],size='Medium wide',name="Don't tell him",vo=[('r5',.15)],sub="You don't have to tell me if you have pickles.",sup=[(.2,2.4,'NO NEED TO CALL',None)],what="Nelson has put the jar in the fridge and his back against the door. He shakes his head: no pickles here."),
 dict(id='S06',s=1.75,board=[.8],size='Close-up',name='The nose',vo=[('r6',.05)],sub="I'll smell them.",sup=[],what="Very close. He shuts his eyes and breathes in."),
 dict(id='S07',s=2.2,board=[1.3],size='Wide',name='One sniff',vo=[],sub="",sup=[],what="No words. The curtains, the lamp and Nelson all go toward his nose. The fridge opens, and the jar comes across the room to his hand."),
 dict(id='S08',s=2.55,board=[1.38],size='Close-up',name='He eats your pickles',vo=[],sub="",sup=[],what="No words. He tips the jar and they go in one after the other. CRUNCH, CRUNCH, CRUNCH."),
 dict(id='S09',s=3.85,board=[1.5],size='Medium',name='Pickles are gone',vo=[('r7',.25)],sub="Pickles are gone. You bought pickles, and they're gone.",sup=[(.3,3.3,'PICKLES ARE GONE',None)],what="Ding. The empty jar goes down between them. Nelson looks inside, to be sure."),
 dict(id='S10',s=2.4,board=[1.0],size='Medium close-up',name="You're welcome",vo=[('r8',.12)],sub="I did it. You're welcome.",sup=[],what="A hand on his heart. He has never been so proud."),
 dict(id='S11',s=2.85,board=[1.7],size='Medium',name='Money or pickles',vo=[('r9',.08)],sub="Pay me if you want. Money, or pickles.",sup=[(1.1,2.85,'MONEY OR PICKLES',None)],what="He holds out the empty jar. Nelson, who has manners, puts in a dollar."),
 dict(id='S12',s=3.65,board=[.6,2.1],size='Close-up',name='Conversion',vo=[('ra',.08)],sub="All money will be converted into pickles.",sup=[],what=["Lid on. One shake, like a cocktail.","There is a pickle in it. He eats it."]),
 dict(id='S13',s=4.5,board=[.7,3.45],size='Medium',name='Just a regular guy',vo=[('rb',.20)],sub="I'm just a regular guy, though.",sup=[(3.1,4.5,'Motion data: mocap.cs.cmu.edu|NSF EIA-0196217','credit')],what=["He says it while he goes round and round, down the kitchen sink. He waves.","SOUND: glug. A hand comes back up and puts the plug in. End."]),
]
START={}; _t=0.
for _s in SHOTS: START[_s['id']]=_t; _t+=round(_s['s']*24)/24
TOTAL=_t
if __name__=='__main__': print(round(TOTAL,1),[ (k,round(v,1)) for k,v in START.items()])
