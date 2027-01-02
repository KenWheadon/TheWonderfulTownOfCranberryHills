"""vog.py KOKORO_DIR [lines] : the voices of the Gummy Bear Emporium. The guy (y1-y6) is Kokoro; Shrimp Detective (s1, s2) is ElevenLabs, cut from src/shrimp_gum.mp3. Writes vo/NAME.mp3 and words.json. Only the tools of vo3.py are used, not its lines."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); src=open(H+'/vo3.py').read(); a=src.index("# ---- the recordings"); b=src.index("def tempo"); c=src.index("# ---- Kokoro"); d=src.index("DOR="); e=src.index("def weep"); f=src.index("for n,S in dict(v1=")
exec(src[:a]+src[b:src.index("for n,(f,r,S) in REC")]+src[c:d]+src[e:f])
GUY=.65*g('am_puck')+.35*g('am_liam'); push=lambda t,sp,li,wi,ho=():weep(say(t,GUY,sp),li,wi,ho,.0)
LINES=dict(
 y1=[(0,'Gummy Bear Emporium.',.94,4.,1.5,[(.60,.88,1.15)])],
 y2=[(0,"We're here.",1.08,2.5,1.4,()),(.05,"Until we're not!",1.06,3.5,1.6,[(.7,.95,1.2)])],
 y3=[(0,"Buy them before they're stolen!",1.32,4.,1.5,()),(.08,"I'm not kidding!",1.2,3.,1.5,())],
 y4=[(0,'Nobody pays us!',1.28,4.,1.5,()),(.05,'Please!',1.15,5.,1.6,[(.3,.8,1.2)]),(.05,'Pay us!',1.15,4.5,1.6,())],
 y5=[(0,"It's me!",1.15,3.5,1.6,()),(.05,'Just a guy, with some gummy bears!',1.25,3.,1.5,())],
 y6=[(0,"I'm.",.80,.5,1.1,()),(.32,'Just a guy.',.84,0.,1.,())])
if __name__=='__main__':
    def tidy(n,y):
        # Kokoro says "Emporiums": the last .16 s of y1 is a hiss that is not in the script
        if n=='y1': y=y[:len(y)-int(.17*SR)].copy(); f=int(.05*SR); y[-f:]*=np.linspace(1,0,f)
        return y
    for n,S in LINES.items(): save(n,[(gp,tidy(n,ends(push(t,sp,li,wi,ho))),t) for gp,t,sp,li,wi,ho in S],'n')
    p=H+'/../src/shrimp_gum.mp3'
    if os.path.exists(p) and os.path.exists(H+'/cuts.json'):
        y=raw(p)
        for n,S in json.load(open(H+'/cuts.json')).items(): save(n,[(gp,ends(y[int(i*SR):int(j*SR)]),t) for gp,i,j,t in S],'n')
    json.dump(W,open(H+'/words.json','w'),indent=0)
