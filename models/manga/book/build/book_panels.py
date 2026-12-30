# Book-only staging for two new pages. Append this block to the end of
# models/manga/source/film6/panels.py (the Second Opinion film scripts) to render them.
# 'wel' = page 4 splash (finished: book/pages/splash.png). 'lineup' = pages 254-255 (not rendered yet).


# ------------------------------------------------------------------ book splash, page 4: Welcome to Cranberry Hills
def town():
    import opinion as O, gown, noir as N, eel as EE, moth, mel as ME, cyclops as CY, folk as FO
    O.MAKE.update(a=lambda d:gown.clown(),b=lambda d:EE.eel(),c=lambda d:moth.dennis(),d=lambda d:ME.melikoi(),f=lambda d:CY.cyclops(),r=lambda d:N.client(),h=lambda d:(lambda q:(setattr(q,'sk_mouth',q.mouth),q)[1])(FO.pig()))
    import shots as S
    W=S.WK; lk=lambda x,y,z=1.5:S.at_(x,y,z); hx=WEL['s'][0]+.55
    return dict(cart=0,vo=[],
        hero=S.WLK(WEL['s'],90,.05,clip='37_01',time=.60,z=W,look=lk(16.6,-.1,1.0),hands=S.CR),
        g=S.WLK(WEL['g'],88,.30,clip='37_01',time=.60,z=W,look=lk(hx,.9,1.75)),
        a=S.P(WEL['a'],50,z=0,look=lk(hx,1.0,1.75)),
        b=S.P(WEL['b'],60,z=W,look=lk(hx,1.0,1.75)),
        c=S.P(WEL['c'],130,z=W,look=lk(hx,1.0,1.6)),
        d=S.WLK(WEL['d'],92,.6,z=W,look=lk(16.6,-.1,1.4)),
        f=S.P(WEL['f'],140,z=W,look=lk(hx,1.0,1.75)),
        r=S.WLK(WEL['r'],95,.2,z=W,look=lk(16.6,-.1,1.5)),
        h=S.P(WEL['h'],70,z=W,look=lk(16.6,-.1,1.6)))
WEL=dict(s=(12.4,1.0),g=(11.6,1.75),a=(13.3,-.35),b=(11.9,.05),c=(12.0,2.45),d=(11.0,.75),f=(13.2,2.3),r=(10.2,2.55),h=(10.4,.2))
P['wel']=dict(s='S36',t=1.0,cam=dict(at=(15.7,.25,1.1),look=(11.9,1.15,1.35),lens=26),fn=T.tidy,set=town,box=(0,0),res=(2138,2200),roll=-3,hide=('street_lamp','tree_small'),drop=('h',))

# ------------------------------------------------------------------ book back matter: The Line-up spread
LX=lambda i:8.89+.78*i
def lineup():
    import opinion as O, gown, noir as N, eel as EE, moth, mel as ME, cyclops as CY, folk as FO
    O.MAKE.update(a=lambda d:gown.clown(),b=lambda d:EE.eel(),c=lambda d:moth.dennis(),d=lambda d:ME.melikoi(),f=lambda d:CY.cyclops(),r=lambda d:N.client(),h=lambda d:(lambda q:(setattr(q,'sk_mouth',q.mouth),q)[1])(FO.pig()))
    import shots as S
    import noir as N; N.HYD=N.V((LX(8)-.30*.5,1.2,N.WALK))
    W=S.WK; Y=1.2; cam=lambda i,z=1.6:S.at_(LX(i),-11.8,z)
    return dict(cart=0,vo=[],world=dict(hydrant=1),
        a=S.P((LX(0),Y),YW,z=W,look=cam(0)),
        r=S.P((LX(1),Y),YW,z=W,look=cam(1)),
        b=S.P((LX(2),Y),YW,z=W,look=cam(2)),
        c=S.P((LX(3),Y),YW,z=W,look=cam(3)),
        g=S.P((LX(4),Y),YW,z=W,look=cam(4)),
        d=S.P((LX(5),Y),YW,z=W,look=cam(5)),
        f=S.P((LX(6),Y),YW,z=W,look=cam(6,2.4)),
        h=S.P((LX(7),Y),YW,z=W,look=cam(7)),
        hero=S.P((5.0,-3.0),YW,z=0))
YW=0
P['lineup']=dict(s='S36',t=1.0,cam=dict(at=(12.0,-11.8,1.1),look=(12.0,1.2,1.1),lens=67),fn=T.tidy,set=lineup,box=(0,0),res=(4276,2600),roll=0,hide=('street_lamp','tree_small','revolver','gun'),drop=('h',),ground='white',fgx=('fire_hydrant',))

# ------------------------------------------------------------------ splash without Melikoi (Ken, Dec 29: he gives the story away on page 4)
# Rendered as 'wel_nomel' (print-art/book/wel_nomel.png). pages/splash.png keeps its first render everywhere
# except where Melikoi stood: that patch comes from wel_nomel (see splash_fix.py).
def town_nomel():
    d_=town(); import shots as S
    d_['d']=S.P((40.0,40.0),0,z=0)          # walked off, far out of shot
    return d_
P['wel_nomel']=dict(P['wel'],set=town_nomel)
