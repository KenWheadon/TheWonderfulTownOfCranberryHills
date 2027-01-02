"""vo_trap.py KOKORO_DIR [lines] : the voices of Bear Trap, both made with Kokoro. Dry Eye Eel (e..) is bm_lewis, slow and 1.3 semitones down, as in Tracksuit Suits. The guy (y..) is the mix he has in the Gummy Bear Emporium commercial. Writes vo/NAME.mp3 and words.json"""
import sys,os,json; H=os.path.dirname(os.path.abspath(__file__)); src=open(H+'/vo3.py').read(); a=src.index("# ---- the recordings"); b=src.index("def tempo"); c=src.index("# ---- Kokoro"); d=src.index("DOR="); e=src.index("def weep"); f=src.index("for n,S in dict(v1=")
exec(src[:a]+src[b:src.index("for n,(f,r,S) in REC")]+src[c:d]+src[e:f])
if ONLY: W.update(json.load(open(H+'/words.json')))
GUY=.65*g('am_puck')+.35*g('am_liam')
def eel(txt,sp,pitch=-1.3): r=2**(pitch/12); v,_=k.create(txt,voice='bm_lewis',speed=sp/r,lang='en-gb',trim=False); v=np.asarray(v).squeeze().astype(float); return cut(np.interp(np.arange(int(len(v)/r))*r,np.arange(len(v)),v),.02)
def crisp(v,c):
    """Kokoro lets a short word ring on, and it is heard as 'limes', 'greens', 'show me in': c seconds off the end, the length stays"""
    if not c: return v
    v=v.copy(); L=np.where(abs(v)>.02*abs(v).max())[0][-1]-int(c*SR); k=int(.035*SR); v[L-k:L]*=np.linspace(1,0,k); v[L:]=0; return v
OFF=dict(y7=(.08,),y9=(.15,),y11=(.13,),y12=(.10,),y15=(.15,.09))
# the guy: (gap, words, speed, semitones up, how lively, [stretched parts])
Y=dict(
 y1=[(0,'Last jar.',.84,0.,1.,())],
 y2=[(0,'Come and get it.',.90,.5,1.2,())],
 y3=[(0,'I got you!',1.05,4.5,1.7,[(.5,.9,1.3)])],
 y4=[(0,'Nobody gets these.',.98,1.5,1.3,())],
 y5=[(0,"I'm watching you.",.90,.5,1.1,())],
 y6=[(0,'Hey!',1.0,4.,1.5,())],
 y7=[(0,'What are you doing?',1.05,1.5,1.3,())],
 y8=[(0,"There's nothing there.",1.0,1.5,1.3,())],
 y9=[(0,'Show me.',.88,1.,1.3,())],
 y10=[(0,'I see one!',1.0,4.,1.7,[(.5,.9,1.2)])],
 y11=[(0,'Green.',.80,2.,1.4,())],
 y12=[(0,'Lime!',.85,4.,1.6,[(.3,.8,1.25)])],
 y13=[(0,'Can I look now?',1.0,1.5,1.4,())],
 y14=[(0,'There is!',.95,4.,1.7,())],
 y15=[(0,'Pineapple.',.80,2.,1.4,()),(.55,'Grape.',.78,1.5,1.4,())],
 y16=[(0,'Cherry.',.85,1.,1.2,())],
 y17=[(0,'Nobody can steal this one.',.88,1.,1.2,())])
E_=dict(e1=[(0,'Gummy bear.',.72)],e2=[(0,'Lemon.',.70)],e3=[(0,'I got lemon.',.80)],e4=[(0,'Those are gummy bears.',.80)],e5=[(0,'Thinking of one.',.80)],e6=[(0,'Cherry.',.68)],e7=[(0,'Not anymore.',.78)],e8=[(0,'Close your eyes.',.82)],e9=[(0,'Both.',.74)],e10=[(0,'What flavor?',.80)],e11=[(0,'Not a flavor.',.80)],e12=[(0,'Mm hmm.',.80)],e13=[(0,"There's another one.",.82)])
for n,S in Y.items(): save(n,[(gp,crisp(ends(weep(say(t,GUY,sp),li,wi,ho,.0)),c),t) for (gp,t,sp,li,wi,ho),c in zip(S,OFF.get(n,(0,)*9))],'n')
for n,S in E_.items(): save(n,[(gp,ends(eel(t,sp)),t) for gp,t,sp in S],None)
json.dump(W,open(H+'/words.json','w'),indent=0)
