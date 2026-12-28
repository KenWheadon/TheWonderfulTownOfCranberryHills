"""The tight cut (version 3): which part of every shot is kept, and how fast. Uses the pictures already rendered.
KEEP: (from, to, rate) in the shot's own seconds; rate 2 shows every second picture. Speech is always rate 1.
Everything then plays at 26 pictures a second instead of 24, voices are shortened to match without changing pitch."""
from shots import SHOTS
FPS=26; END=2.0
KEEP=dict(
 S01=[(.55,4.25,1)],
 S02=[(.45,4.0,1),(4.0,4.55,2),(4.55,5.32,1),(5.32,5.58,2),(5.58,6.25,1)],
 S03=[(.65,3.65,1),(3.65,4.2,2),(4.2,5.2,1),(5.2,6.6,2),(6.6,7.6,1)],
 S04=[(.2,1.55,1),(1.55,3.15,2),(3.15,4.6,1)],
 S14=[(.35,1.95,1),(1.95,2.25,2),(2.25,3.7,1),(3.7,4.1,2),(4.1,7.25,1),(7.25,7.7,2),(7.7,8.2,1)],
 S15=[(.35,1.5,1),(1.5,2.25,2),(2.25,4.25,1),(4.25,4.6,2),(4.6,5.8,1)],
 S16=[(.2,1.65,1)],
 S05=[(.5,1.55,1),(1.55,2.05,2),(2.05,3.15,1)],
 S06=[(.45,4.9,1)],
 S07=[(.6,2.05,1),(2.05,3.05,2),(3.05,3.8,1),(3.8,4.95,2),(4.95,6.15,1)],
 S08=[(.6,5.0,1)],
 S09=[(.2,2.6,1),(2.6,3.6,2),(3.6,4.9,1)],
 S10=[(.4,1.2,2),(1.2,2.25,1),(2.25,3.95,2),(3.95,6.7,1)],
 S11=[(.45,3.65,1),(3.65,3.85,2),(3.85,4.92,1),(4.92,5.3,2),(5.3,6.65,1)],
 S12=[(.1,3.65,1),(3.65,3.98,2),(3.98,6.15,1),(6.15,6.45,2),(6.45,8.0,1)],
 S13=[(.05,1.5,1),(1.5,1.8,2),(1.8,5.0,1)])
SEG={}; FR={}
for s in SHOTS:
    i=s['id']; F=[]; G=[]
    for a,b,r in KEEP[i]:
        a,b=round(a*24),round(b*24); f=list(range(a,b,r)); G.append((a/24,b/24,len(F)/FPS,(len(F)+len(f))/FPS,r)); F+=f
    SEG[i]=G; FR[i]=[k+1 for k in F]            # numbers of the pictures to show
DUR={i:len(f)/FPS for i,f in FR.items()}
START={}; t=0.
for s in SHOTS: START[s['id']]=t; t+=DUR[s['id']]
TOTAL=t
def warp(i,t):
    """seconds in the rendered shot -> seconds in the tight cut of that shot"""
    for a,b,x,y,r in SEG[i]:
        if t<b: return x+(y-x)*max(0.,t-a)/(b-a)
    return DUR[i]
