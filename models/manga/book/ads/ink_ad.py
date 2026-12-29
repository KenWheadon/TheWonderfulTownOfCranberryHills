"""ink_ad.py NAME.. : turns the passes of shoot.py into the book's look: black lines, dot screens, red as the one spot colour, and Melikoi's blue on Melikoi only.
Writes NAME.png at twice its size in the book."""
import sys,os,json,numpy as np,cv2
HERE=os.path.dirname(os.path.abspath(__file__)); D=os.environ.get('AD_OUT',HERE+'/out')+'/'
RED=np.array((226,52,38),np.float32)/255; BLUE=np.array((24,98,222),np.float32)/255; INK=9/255
# cuts: where black, dark, middle and light tone end (0..1). gain: brightness. red: hue width in degrees and least saturation
P=dict(cuts=(.13,.27,.42,.60),own=.5,gain=1.,hue=11,sat=.60,alb=.10,dl=.02)
SET=dict(gary=dict(gain=1.3,own=.2),sushi=dict(gain=1.25,own=.12,hue=14),melikoi=dict(gain=1.0,hue=22,sat=.42,own=.35),ducks=dict(gain=1.05,own=.3,alb=.07),bank=dict(gain=.95,own=.4),pizza=dict(gain=.9,cuts=(.13,.27,.47,.70),alb=.055,hue=22,sat=.5),
 dennis=dict(gain=.95,own=.3,cuts=(.17,.32,.48,.66)),rugs=dict(gain=1.2,hue=14,sat=.55),shoes=dict(gain=1.05),laundry=dict(gain=.88,hue=22,sat=.5),mart=dict(gain=.88),diner=dict(gain=.92,own=.35))
# signs, as four corners (0..1), so their words stay sharp. board: pale words on black; paper: dark words on white; word: only the pale words, on whatever is there
SIGN=dict(pizza=[('board',.44,(.514,.205,.888,.168,.889,.522,.514,.522))],
 rugs=[('board',.42,(.035,.283,.947,.283,.947,.422,.035,.422)),('word',.55,(.36,.19,.61,.19,.61,.24,.36,.24)),('paper',.5,(.189,.585,.259,.585,.259,.695,.189,.695)),('paper',.5,(.711,.585,.786,.585,.786,.695,.711,.695))],
 mart=[('paper',.45,(.368,.49,.848,.462,.848,.53,.368,.55)),('paper',.4,(.422,.578,.78,.564,.78,.607,.422,.614))],
 shoes=[('board',.6,(0,.236,.925,.256,.925,.366,0,.372)),('paper',.33,(.582,.432,.784,.43,.784,.638,.582,.638))],
 ducks=[('paper',.45,(.095,.775,.685,.802,.683,.885,.095,.862))],
 sushi=[('board',.45,(.202,.182,.557,.186,.557,.31,.202,.312))],
 diner=[('paper',.42,(.396,.19,.565,.245,.563,.47,.392,.42)),('board',.5,(.602,.285,.75,.325,.747,.44,.602,.42)),('paper',.42,(.768,.315,.853,.335,.852,.482,.764,.465))])
def screen(h,w,cov,pitch,ang=45):
    y,x=np.mgrid[0:h,0:w].astype(np.float32); a=np.radians(ang); u=(x*np.cos(a)+y*np.sin(a))/pitch; v=(-x*np.sin(a)+y*np.cos(a))/pitch
    d=(np.cos(2*np.pi*u)+np.cos(2*np.pi*v))/4+.5; lut=np.sort(d[::7,::7].ravel()); thr=np.interp(1-cov,np.linspace(0,1,len(lut)),lut); return np.clip((d-thr)*pitch*1.6+.5,0,1)
def ink(n):
    p={**P,**SET.get(n,{})}; z=np.load(D+n+'.npz'); J=json.load(open(D+n+'.json')); mi,oi=z['mi'].astype(int),z['oi'].astype(int); nm=z['n'].astype(np.float32); dep=z['z']; alb=np.nan_to_num(z['alb'].astype(np.float32)); H,W=mi.shape
    names=np.array(['']+[J['mat'].get(str(i),'') for i in range(1,max(mi.max(),len(J['mat']))+1)]); M=lambda *q:np.isin(mi,[i for i,k in enumerate(names) if k and k.startswith(q)])
    c=cv2.imread(D+n+'_c.png')[...,::-1].astype(np.float32)/255; C=cv2.resize(c,(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1)
    S=cv2.bilateralFilter(C.astype(np.float32),9,.12,5); Y=(S@np.array((.3,.55,.15),np.float32))*p['gain']; Y=cv2.medianBlur(Y.astype(np.float32),5)
    # half the light in the picture, half the thing's own colour, so walls and cloth read as one tone
    ag=np.clip(alb,0,1)**(1/2.2); seen=alb.sum(2)>1e-3; ay=cv2.medianBlur((ag@np.array((.3,.55,.15),np.float32)).astype(np.float32),5); k=p['own']; Y=np.where(seen,Y*(1-k)+ay*k*p['gain'],Y)
    cov=np.array((1.,.60,.34,.13,0.),np.float32)[np.digitize(Y,p['cuts'])]; cov=cv2.medianBlur((cov*255).astype(np.uint8),11)/255.
    if n=='dennis': su=M('outfit_toigo_suit'); cov=np.where(su,np.where(Y>.62,0.,np.where(Y>.40,.60,1.)),cov)      # a black suit, a white shirt
    cov=np.where(M('Skin','skin')&(cov<.9),np.where(Y<p['cuts'][1]*.8,.18,0),cov)      # faces stay clean
    if n=='bank': cov=np.where(M('GreenM')&(z['n'][...,2]>.8),0.,cov); cov=np.where(M('Bun')&~M('BunIn'),.34,cov); cov=np.where(M('Beef'),1.,cov)      # a white counter, so the money shows
    if n=='mart': cov=np.where(M('hair','eyebrows'),1.,cov)
    if n=='melikoi': cov=np.where(M('Felt'),1.,cov); cov=np.where(M('Trench'),np.where(Y<.42,.40,.20),cov); pic=M('Pic')&~M('PicFrame'); cov=np.where(pic&(cov>.2),.34,cov)      # his hat black, the portraits behind him pale
    # red, where the picture is red
    hsv=cv2.cvtColor(np.where(seen[...,None],ag,C).astype(np.float32),cv2.COLOR_RGB2HSV); hue=np.minimum(hsv[...,0],360-hsv[...,0]); red=(hue<p['hue'])&(hsv[...,1]>p['sat'])&(hsv[...,2]>.30)&~M('Skin','skin'); red=cv2.medianBlur(red.astype(np.uint8)*255,5)>127
    if n=='bank': red|=M('Strap')&~M('StrapInk')      # the money bands
    blue=M('ShrimpShellB') if n=='melikoi' else np.zeros_like(red); red&=~blue; spot=red|blue
    cov=np.where(spot,np.where(Y<p['cuts'][0]*.9,1.,0.),cov)
    # lines
    iz=1/np.maximum(dep,.05); far=dep>1e3; iz[far]=0; lap=lambda ax:np.abs(np.roll(iz,1,ax)+np.roll(iz,-1,ax)-2*iz)*np.minimum(dep,60); dl=np.maximum(lap(0),lap(1))
    step=lambda a:(a!=np.roll(a,-1,0))|(a!=np.roll(a,-1,1)); g=cv2.GaussianBlur(nm,(0,0),1.); g/=np.linalg.norm(g,axis=2,keepdims=True)+1e-6; cr=np.maximum(1-(g*np.roll(g,-2,0)).sum(2),1-(g*np.roll(g,-2,1)).sum(2))
    fur=M('MothFur','Antenna','hair'); As=cv2.GaussianBlur(cv2.cvtColor(C.astype(np.float32),cv2.COLOR_RGB2GRAY),(0,0),1.); al=np.maximum(np.abs(As-np.roll(As,-2,0)),np.abs(As-np.roll(As,-2,1)))>p['alb']
    line=lambda m,s,t:cv2.GaussianBlur(m.astype(np.float32),(0,0),s)>t
    fine=(dl>p['dl'])|step(oi)|step(mi)|((cr>.16)&~far); fine&=~(cv2.erode(fur.astype(np.uint8),np.ones((5,5)))>0); al&=~fur
    if n=='dennis': an=cv2.dilate(M('Antenna').astype(np.uint8),np.ones((9,9)))>0; fine&=~an; al&=~an; dl=np.where(an,0,dl)
    I=line(fine,1.4,.14)|line(al,1.2,.22)|line((dl>.10)&~fur&(dep<3.4),2.5,.13)
    dark=cov>=.97; dk=cv2.erode(dark.astype(np.uint8),np.ones((7,7)))>0; wl=line((dl>p['dl'])|step(oi)|((cr>.16)&~far),1.3,.16)&dk&~fur; I&=~dk
    if blue.any(): thin=np.isin(oi,[i for i in range(1,max(oi.max(),1)+1) if J['ob'].get(str(i),'').startswith(('feelers','legs'))]); I&=~(thin&blue)
    K=screen(H,W,cov.astype(np.float32),13); K=np.where(dark,1,np.where(cov<=.01,0,K)); K=np.where(I,1,K); K=np.where(wl,0,K)
    if n=='dennis': K=np.where(an,cv2.GaussianBlur(C@np.array((.3,.55,.15),np.float32),(0,0),1.2)<.60,K)      # feathery antennae
    for mode,t,q in SIGN.get(n,[]):
        m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[(np.array(q).reshape(4,2)*(W,H)).astype(np.int32)],1); m=(m>0)&~M('hair','Skin','skin','eyebrows','outfit'); y=C@np.array((.3,.55,.15),np.float32); h=cv2.cvtColor(C.astype(np.float32),cv2.COLOR_RGB2HSV); r=(np.minimum(h[...,0],360-h[...,0])<16)&(h[...,1]>.5)&(h[...,2]>.45)
        if mode=='word': w=m&(y>t); K=np.where(m,0 if red[m].mean()>.5 else np.where(I|dark,.0,K),K); K=np.where(m&(red.sum()>0)&~w&(red[m].mean()<=.5),screen(H,W,np.full((H,W),.62,np.float32),13),K); K=np.where(w,0,K); spot=np.where(w,False,spot)
        elif mode=='board': K=np.where(m,(y<t)&~r,K); spot=np.where(m,r,spot)
        else: K=np.where(m,(y<t)&~r,K); spot=np.where(m,r,spot)
    out=np.ones((H,W,3),np.float32); R=np.where(blue[...,None],BLUE,RED); out=np.where(spot[...,None],R,out); out=out*(1-K[...,None])+INK*K[...,None]
    cv2.imwrite(D+n+'.png',(out*255+.5).astype(np.uint8)[...,::-1])
for n in sys.argv[1:]: ink(n); print(n)
