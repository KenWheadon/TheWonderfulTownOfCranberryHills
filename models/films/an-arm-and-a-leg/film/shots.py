"""AN ARM AND A LEG. 24 pictures a second, metres and seconds. The set is in mortgage.py, the staging in mortgage_acts.py (one function per shot, with the shot's name).
p Pancake Man, g Gold Suit Man, n Nelson next door."""
import math
import bpy
from mathutils import Vector
from motion import curve, smooth
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi; S=smooth
def ev(v,t): return v(t) if callable(v) else v if isinstance(v,(int,float)) else curve(v,t) if isinstance(v[0],(list,tuple)) else v
SHOTS=[
 dict(id='S01',s=4.4,title=(1.0,3.6),board=[2.2],size='Wide',name='Home',vo=[],what='A little blue house. Pancake Man steps out with his morning coffee. Next door, Nelson sits politely at an empty plate.'),
 dict(id='S02',s=4.0,board=[1.9],size='Medium',name='The fork',vo=[('p1',.75)],what='A fork comes over the fence and tests him. "Excuse me? Are you... EATING me?"'),
 dict(id='S03',s=3.6,board=[2.4],size='Medium',name='A person',vo=[('p2',.35)],what='"I\'m a PERSON! I have a MORTGAGE!" He points at the proof.'),
 dict(id='S04',s=2.6,board=[1.2],size='Medium close-up',name='Fair enough',vo=[('n1',.5)],what='Nelson lowers the fork. "Oh. Sorry."'),
 dict(id='S05',s=3.4,board=[1.5],size='Wide',name='The rate',vo=[('g1',.55)],what='Gold Suit Man runs in and spins the board. "BUSINESS IS GOOD!" 4% becomes 9%.'),
 dict(id='S06',s=3.8,board=[2.7],size='Wide',name='Up',vo=[('p3',1.75)],what='Pancake Man takes hold of his own door knob. The house goes up with the rate, and so does he.'),
 dict(id='S07',s=2.8,board=[1.4],size='Wide',name='Very up',vo=[],what='From above: his feet, the coffee going down, the garden the size of a tablecloth.'),
 dict(id='S08',s=2.6,board=[1.3],size='Medium',name='The neighbour',vo=[('n2',.6)],what='Nelson looks up and puts the syrup on the table. "Rates went up."'),
 dict(id='S09',s=3.2,board=[2.3],size='Medium close-up',name='Business',vo=[('g2',.15)],what='"Business... is good." He flips the board with one finger. 0%.'),
 dict(id='S10',s=3.2,board=[1.15],size='Wide',name='Down',vo=[],what='The house comes down, through the lawn, into a great deal of water. Only the chimney is left.'),
 dict(id='S11',s=2.9,board=[1.6],size='Medium',name='Underwater',vo=[('n3',.75)],what='Nelson, soaked, a mackerel on his plate and a candle on the table. "Now he\'s underwater."'),
 dict(id='S12',s=4.0,board=[1.9],size='Medium wide',name='Breakfast',vo=[('p4',1.0)],what='The kitchen, full of water. He tries to finish his coffee. "FISH! I\'m covered in FISH!"'),
 dict(id='S13',s=3.0,board=[1.7],size='Wide',name='The spatula',vo=[('g3',.9)],what='Gold Suit Man slides a spatula the size of a drawbridge under the house. "Business is GOOD!"'),
 dict(id='S14',s=2.4,board=[1.2],size='Close-up',name='He knows that sound',vo=[('p5',.95)],what='Something flat and shiny passes the kitchen window. A pancake knows what that is. "Oh no."'),
 dict(id='S15',s=3.4,board=[1.35],size='Wide',name='The flip',vo=[],what='The house is flipped, end over end, out of the pond.'),
 dict(id='S16',s=3.0,board=[1.5],size='Medium wide',name='Inside the flip',vo=[('p3',.5)],what='The same thing from the kitchen. He goes round, the wall goes round, the fish go round.'),
 dict(id='S17',s=2.4,board=[1.3],size='Wide',name='Golden side up',vo=[],what='It lands on its roof, neatly, in its own hole.'),
 dict(id='S18',s=3.0,board=[1.4],size='Medium',name='The spine',vo=[('p6',.5)],what='He leans out of the upside-down door. "THAT WAS MY SPINE!"'),
 dict(id='S19',s=2.6,board=[1.2],size='Medium',name='What they do',vo=[('n4',.65)],what='Nelson pours himself a glass of wine by candlelight. "They flip houses."'),
 dict(id='S20',s=3.2,board=[1.9],size='Medium wide',name='For sale',vo=[('p7',1.35)],what='He hammers in a sign. FOR SALE. AN ARM AND A LEG. "Who wants it NOW?!"'),
 dict(id='S21',s=3.0,board=[2.1],size='Medium close-up',name='A fair price',vo=[('g4',1.05)],what='Gold Suit Man reads the price. "Business is good!" He takes off his arm.'),
 dict(id='S22',s=4.2,board=[1.1,3.3],size='Wide',name='Sold',vo=[('g6',1.9)],what='He pays in full and hops up to his new front door, one arm and one leg lighter. He is made of ham.'),
 dict(id='S23',s=2.2,board=[1.5],size='Medium close-up',name='Paperwork',vo=[],what='Nelson has been following this. He ties on a napkin.'),
 dict(id='S24',s=3.0,board=[1.6],size='Close-up',name='Free',vo=[('p8',.7)],what='Pancake Man, hugging an arm and a leg. No mortgage. "Oh my GOD!" Behind him a fork comes up like the sun.'),
 dict(id='S25',s=4.0,board=[2.6],size='Close-up',name='A person?',vo=[('p9',.45)],what='The fork taps him. "I\'m a PERSON! I have a..." He looks for it.'),
 dict(id='S26',s=3.0,board=[1.5],size='Wide',name='The mortgage',vo=[('g5',1.0)],what='There it goes. Gold Suit Man waves from the upside-down door with the arm he has left. "Business is good."'),
 dict(id='S27',s=4.8,board=[1.2,4.0],size='Medium wide',name='It comes with ham',vo=[('pa',.25),('n5',2.75)],what='"Mm. ...Oh no." Nelson\'s table is laid for a wedding. "Ooh. It comes with ham."'),
 dict(id='S28',s=2.2,board=[1.3],size='Medium close-up',name='Business is good',vo=[],what='The arm agrees. Thumbs up. End.'),
]
START={}; _t=0.
for _s in SHOTS: START[_s['id']]=_t; _t+=round(_s['s']*24)/24
TOTAL=_t
if __name__=='__main__': print(round(TOTAL,1),[ (k,round(v,1)) for k,v in START.items()])
