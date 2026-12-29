def nest(n=86,loose=26,over=12,k=44,seed=5):
    """noodles for her bowl, combed like hair: they start under the hat, wind down side by side, and some hang over the rim; a few loose ones lie across. Metres, from the foot of the bowl"""
    import numpy as np
    rg=np.random.default_rng(seed); u=np.linspace(0,1,k); Z=lambda q:.080+.095*np.clip(1-(np.minimum(q,.158)/.158)**2.1,0,1)**.85; A=[]
    for g in range(2):          # two layers, the lower one fills the gaps
        for i in range(n):
            a=6.283*(i+.5*g+rg.uniform(-.2,.2))/n; r0=(.022,.05,.085,.035)[i%4]; r=r0+(.150-r0)*u; th=a+1.15*u+.10*np.sin(u*5+a*3)+.05*np.sin(u*11+i); A.append(np.stack([r*np.cos(th),r*np.sin(th),np.maximum(Z(r)+(.011 if g else .003)+.0025*np.sin(u*7+i*1.7),.112)],1))
    for i in range(over):
        a=6.283*(i+rg.uniform(-.35,.35))/over; L=rg.uniform(.03,.11); q=np.linspace(0,1,k); m=.62; r=np.where(q<m,.07+(.176-.07)*(q/m),.176+.006*np.sin((q-m)*14+i)); z=np.where(q<m,np.maximum(Z(r)+.021,.128+.006*np.sin(q/m*3.14)),.128-L*np.clip((q-m)/(1-m),0,1)**1.1); th=a+.8*np.minimum(q,m)+.10*np.sin(q*9+i); A.append(np.stack([r*np.cos(th),r*np.sin(th),z],1))
    for i in range(loose):
        a=rg.uniform(0,6.283); r=rg.uniform(.05,.11); w=rg.choice([-1,1])*rg.uniform(1.2,2.4); th=a+w*u; q=r+.028*np.sin(u*rg.uniform(3,7)+i); A.append(np.stack([q*np.cos(th),q*np.sin(th),Z(q)+.022],1))
    import melt as M; return M.smooth(np.stack(A),5)
