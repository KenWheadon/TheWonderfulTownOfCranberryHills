"""effects.py : what is seen is heard. The song's own mix.py calls add() when FILM names this folder; it hands over its tools (put, noise, filt, X, Q ...) and its tracks.
Times are seconds from the start of a shot, the same numbers as in shots.py."""
import os,subprocess,numpy as np
H=os.path.dirname(os.path.abspath(__file__))
def add(G):
    SR,X,put,noise,nz,fade,filt,Q,fx,talk,hz,vibe,ky,hn=[G[k] for k in 'SR X put noise nz fade filt Q fx talk hz vibe ky hn'.split()]
    S=lambda b,t:Q(b)+t                                                     # a shot is known by the beat it starts on
    dec=lambda d,k:np.exp(-X(d)*k)
    def sweep(a,b,d,k=8): x=X(d); return fade(np.sin(2*np.pi*np.cumsum(a*(b/a)**(x/d))/SR)*np.exp(-x*k),.002,.03)
    def tap(t,f,d=.12,g=.3,p=0.): x=X(d); put(fx,fade(np.sin(2*np.pi*f*x)*np.exp(-x*40)+.5*nz(noise(d,f,min(f*5,12000)))*np.exp(-x*90),.001,.02),t,g,p)
    def glass(t,f=2350,g=.14,p=0.): x=X(.5); put(fx,fade(sum(np.sin(2*np.pi*f*r*x)*np.exp(-x*k)*a for r,k,a in((1,12,1),(2.31,20,.5),(3.9,34,.3)))/1.8,.001,.05),t,g,p)
    def pop(t,g=.45,p=0.): put(fx,sweep(260,1150,.11,9),t,g,p); put(fx,nz(noise(.03,900,5000))*dec(.03,120),t+.085,g*.35,p)
    def shh(t,d,a,b,g,p=0.): put(fx,nz(noise(d,a,b))*np.sin(np.pi*X(d)/d)**1.5,t,g,p)
    pop(S(40,.95),.5,.25); glass(S(40,1.05),1900,.07,.2)                    # the song comes out of Mr. Noon
    shh(S(44.5,.55),.65,500,3200,.16)                                        # the smell of it
    glass(S(44.5,1.36),1700,.10); [tap(S(44.5,1.50+.07*i),1500-150*i,.06,.20) for i in range(3)]; glass(S(44.5,1.52),2500,.13)     # in the jar, and the lid
    shh(S(56,3.0),.3,300,1500,.13,-.1); [(tap(S(56,3.28+w),240+40*i,.16,.55/(1+i*1.3),-.1),glass(S(56,3.28+w),980+130*i,.07/(1+i),-.1)) for i,w in enumerate((0,.13,.22,.28,.32,.35))]      # the record lies down
    pop(S(72,.88),.45,.3)                                                    # and out of the woman with chips
    tap(S(76,.85),120,.2,.9); tap(S(76,.86),900,.07,.35); shh(S(76,1.0),.10,900,4000,.10)           # HEARD
    [glass(S(128,.4+.62*i),1900+170*((i*3)%5),.055,-.6+.24*i) for i in range(6)]                    # a finger along the jars
    for i,m in enumerate((79,83,86,91)): put(ky,vibe(m,.5),S(192,.12+.07*i),.10,-.3+.2*i)           # the gold one
    for i in range(4): shh(S(208,1.9+.10*i),.30,500,2600,.10,-.45+.3*i)      # turn around!
    def munch(t,g,hard=0):                                                   # shellac between teeth
        r=np.random.default_rng(int(t*1000)); d=.34 if hard else .17; v=np.zeros(int(d*SR))
        for q in np.sort(r.uniform(0,d*.75,26 if hard else 9)): n=nz(noise(.03,500,r.uniform(3000,9000)))*dec(.03,r.uniform(90,220))*r.uniform(.3,1); i=int(q*SR); v[i:i+len(n)]+=n[:len(v)-i]
        put(fx,fade(nz(v),.001,.04),t,g,.35)
    munch(Q(237)-.02,1.15,1); tap(Q(237),150,.2,.7,.3)                       # CRUNCH
    for k in range(3): munch(S(232,3.05+.33*k),.42)
    for k in range(9): munch(S(239,.05+.33*k),.36)
    shh(S(245,3.42),.35,300,1800,.10); tap(S(245,3.78),620,.10,.35); tap(S(245,3.95),560,.08,.16)    # CLOSED
    for i,(m,t) in enumerate(((88,3.60),(84,3.74))): put(fx,vibe(m,.5),S(245,t),.09,.4)               # the bell on the door
    v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',H+'/../vo/g_song.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    n=int((Q(255.95)-Q(253.92))*SR); v=v[:n].copy(); w=int(.02*SR); v[-w:]*=np.linspace(1,0,w); put(talk,nz(v)*.5,Q(253.92),1.5,-.05)                     # one left
    put(fx,sweep(190,90,.16,16),Q(255.95),.6,-.05); shh(Q(255.95)-.18,.18,300,1400,.10,.1); put(fx,filt(noise(.20,120,420),120,420)*dec(.2,9)*3,Q(255.95)+.02,.10)      # the finger
    for i,(m,d) in enumerate(((65,1.3),(69,1.3),(72,2.2))): put(ky,vibe(m,d),Q(257.6)+.16*i,.20,-.2+.2*i)                                                # the title, quietly: it might be listening
