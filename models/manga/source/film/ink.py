"""ink.py PANEL.. : turns the art passes into manga: ink lines, flat tones, screentone. art/PANEL.png is RGB (black, white, one red)"""
import sys,os,json,numpy as np,cv2
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from panels import PANELS
import panels
D2=getattr(panels,'DRAFT2',False)      # redrawn chapters: thick, pale, outlined noodles
PRINT=getattr(panels,'PRINT',False)      # a chapter laid out for the printed book: heavier thin lines, and the picture is kept at twice page size until the page is put together
SC=float(os.environ.get('SC','1')); BOOK=os.path.basename(os.path.dirname(os.path.abspath(__file__)))[4:]; D=os.path.expanduser(f'~/w/art{BOOK}/' if SC==1 else f'~/w/rough{BOOK}/')
if BOOK=='fl': BOOK='15'      # Floppy Business, a bonus comic, is inked by the rules of chapter 15
N9=BOOK in('9','10')      # chapter 10 is inked by the rules of chapter 9, and has some of its own
NC=BOOK in('7','fb')      # chapter 7 and Farty Boys have the same people, band and rules
BLUE=(24,98,222); BL=BOOK in('5','12','22','23','24','fp') or bool(os.environ.get('BLUE'))      # chapters with Melikoi, or his family, have blue as well
NIGHT=tuple(f'S{i}' for i in(16,17,18,19,21,22,23,24,25,26,27,28,29,30,42,43,44,45,47))      # chapter 8, out of town under the moon
TEX=('Asphalt','Walk','Kerb','Brick','Stone','Tan','OWall','OFloor','Ceil','Hall')+(('Cedar','Hinoki','Floor','Plaster') if BOOK in('2','14') else ('Paper','HFloor','HomeWains','Hall') if BOOK=='4' else ('ClinicW','ClinicF','ORtile','ORfloor','WardW','WardT','HallW','HallF','HallLow','SFloor','ShrinkW','LabW','LabF','Pad','Desert','Board','CeilW','Rug') if BOOK=='6' else ('KitW','KitF','KitLow','GymW','GymF','GymLow','Backdrop') if BOOK=='fp' else ('LibW','LibF','OakDoor') if NC else ('Turf','Dirt','Bark','Section','Terracotta','Crust') if BOOK=='8' else ('Panel','CityHill') if N9 else ('Plaster','Coat') if BOOK=='12' else ())
# blur and threshold of the thin lines: far away, feelers and legs, white on black. In print none may be thinner than .75 pt, 3 pixels
FAR,FEEL,WHITE=((1.5,.13),(1.5,.15),(1.5,.15)) if PRINT and SC==1 else ((1.0,.17),(1.15,.20),(1.1,.20))
CHAR=('ShrimpShell','BeadEye')
def lum(a): return a[...,0]*.3+a[...,1]*.55+a[...,2]*.15
def screen(h,w,cov,pitch,ang=45,ox=0,oy=0,line=False):
    """coverage map 0..1 -> dot screen, 0..1 ink"""
    y,x=np.mgrid[0:h,0:w].astype(np.float32); a=np.radians(ang); u=((x+ox)*np.cos(a)+(y+oy)*np.sin(a))/pitch; v=(-(x+ox)*np.sin(a)+(y+oy)*np.cos(a))/pitch
    if line: t=np.abs((u%1)-.5)*2; return np.clip((cov-t)*pitch*.5+.5,0,1)
    d=(np.cos(2*np.pi*u)+np.cos(2*np.pi*v))/4+.5      # 1 at dot centre, .5 checker, 0 hole centre
    lut=np.sort(d[::7,::7].ravel()); thr=np.interp(1-cov,np.linspace(0,1,len(lut)),lut); return np.where(cov>=.999,1.,np.clip((d-thr)*pitch*1.6+.5,0,1)).astype(np.float32)      # full cover is solid: at print size it had a pale speck in every cell
def ink(pid,save=True):
    p=PANELS[pid]; z=np.load(D+pid+'.npz'); J=json.load(open(D+pid+'.json')); w,h=[int(x*SC) for x in p['res']]; W,H=w*2,h*2
    mi=z['mi'].astype(int); oi=z['oi'].astype(int); nm=z['n'].astype(np.float32); dep=z['z'].astype(np.float32); alb=z['alb'].astype(np.float32); lit=z['lit'].astype(np.float32); emi=z['emi'].astype(np.float32); glo=z['glo'].astype(np.float32)
    names=np.array(['']+[J['mat'].get(str(i),'') for i in range(1,max(mi.max(),len(J['mat']))+1)]); M=lambda *q:np.isin(mi,[i for i,n in enumerate(names) if n and n.startswith(q)])
    on=np.array(['']+[J['ob'].get(str(i),'') for i in range(1,max(oi.max(),len(J['ob']))+1)])
    sky=(oi==0)|(M('Street') if BOOK in('2','14') else False); tex=M(*TEX); shell=M('ShrimpShell'); pasta=M('Pasta','Spag','pasta','Noodle','BeamNoodle','BeamCore','DryPasta')|(M('Tongue')&(alb[...,1]>.42)&(BOOK in('2','14'))); bead=M('BeadEye'); fig=dep<p.get('near',0) if p.get('near') else np.zeros_like(sky)
    if BOOK in('14','15','29','30') and M('Frog_small').any(): alb[M('Frog_small')]=(.30,.33,.36)      # Dart without his spots, or nobody finds the scar
    # ---- light: calm the grain, then bring it to picture size
    L=np.nan_to_num(lum(np.clip(lit,0,30))); L=cv2.medianBlur(np.sqrt(L).astype(np.float32),5); L=cv2.bilateralFilter(L,9,.25,5); L=cv2.resize(L,(W,H),interpolation=cv2.INTER_CUBIC)
    L=cv2.medianBlur(L,5); sg=3 if SC==1 else 1.2; dn=lambda q:cv2.GaussianBlur(cv2.resize(q.astype(np.float32),(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),sg); Lt=cv2.resize(dn(L*tex)/np.maximum(dn(tex),1e-3),(W,H)); L=np.where(tex,Lt,L); L=np.clip(L,0,4)**2
    E=cv2.resize(lum(np.clip(np.nan_to_num(emi),0,20)),(W,H)); Gz=cv2.resize(cv2.medianBlur(np.clip(lum(np.nan_to_num(glo)),0,20).astype(np.float32),3),(W,H))
    A=lum(np.clip(alb,0,1)); 
    # flat colour for each material, so walls and cloth read as one tone
    mm=np.bincount(mi.ravel(),A.ravel())/np.maximum(1,np.bincount(mi.ravel())); keep=~(tex|shell|M('Outfit','outfit','Trench')); F=np.where(keep,A,mm[mi])
    TONE={'ShrimpShell':.55,'Trench':.20,'outfit_toigo_male_double':.20,'Skin':.8,'skin':.8,'Pasta':.95,'Felt':.07,'BeadEye':.0,'Moray':.42,'outfit_toigo_halter':.03,'OWall':.34,'OFloor':.12,'Walk':.20,'Asphalt':.03,'Tan':.26,'Stone':.34,'Brick':.20,'outfit_toigo_male_double-breasted_suit.001':.004,**p.get('tone',{})}
    for n,v in TONE.items(): F=np.where(M(n),v,F)
    if BOOK in('2','14'):      # every frog keeps the tone of his own suit
        om=np.bincount(oi.ravel(),A.ravel())/np.maximum(1,np.bincount(oi.ravel())); F=np.where(M('outfit_toigo_male'),om[oi]*.9,F); F=np.where(M('Frog_','Drum_'),A*.42,F); F=np.where(M('outfit')&~M('outfit_toigo_male'),mm[mi]*.5,F)
    F=np.where((BOOK in('','4','5','6','7','9','10','fb'))&M('outfit_toigo_male_double')&(A>.42),.9,F)
    if BOOK=='6':      # everybody's own clothes, hair and skin
        ma=lambda q:np.isin(mi,[i for i,n in enumerate(names) if n==q or n.startswith(q+'.')]); Al=cv2.GaussianBlur(A,(0,0),max(.6,2.5*SC)); sk6=M('Skin','skin'); hr=M('hair','eyebrows','Tache'); scr=(M('outfit_male_casualsuit')&(Al<.35))|M('ScrubCap','Drape')
        F=np.where(M('SteelB','CartSteel','Silver','LampShell','GoldF'),.55,F); F=np.where(M('outfit_toigo_male_double-breasted_suit.')&(Al>.30),.9,F); F=np.where(M('outfit_toigo_female'),np.where(Al>.30,.9,.2),F); F=np.where(M('LabCoat'),.9,F); F=np.where(M('outfit_male_elegant'),.12,F); F=np.where(M('MaskPaper','Gauze','Sheet','Chart','PaperF','RollPaper','PaperHat','WaxPaper','BlotPaper','RockW','LaunchSmoke','Enamel'),.95,F)
    F=np.clip(F,.004,1)**.6
    fig=~(tex|sky)&(dep<p.get('fig',4.5))&~M('Cream','Pane','LitPane','Mull','Fascia','Awn','DarkWood','Wains','WinFrame','Slat','Ceil','Outside','metal','drawer','wooden','vintage','Green')
    V=np.sqrt(L*p.get('exp',1.6))*F*np.where(fig,p.get('fexp',1.45),p.get('bexp',1.))*np.where(shell,p.get('sexp',1.),1.)
    q=p.get('cuts',(.16,.28,.44,.62)); lev=(1.,.62,.34,.13,0.); fl=(1.,.46,.18,0.,0.); x=np.digitize(V,q); cov=np.where(fig,np.array(fl,np.float32)[x],np.array(lev,np.float32)[x]).astype(np.float32)
    cov[M('Pasta')&(cov<.5)]=0; cov[M('Pasta')&(cov>=.46)&(cov<.9)]=.34
    mo=M('Moray')
    if mo.any(): As0=cv2.GaussianBlur(A,(0,0),5. if SC==1 else 2.); md=np.median(As0[mo]); cov[mo&(As0<md*.80)]=.55; cov[mo&(As0<md*.45)]=1
    if mo.any(): cov[mo&(cov<.2)]=.13
    cov[M('EelEye','FrogEye')]=0; cov[M('EelPupil')]=1; cov[M('Fang')]=0
    glow=(E>.12)&~sky; cov[glow|M('LitPane')]=0; cov[sky]=p.get('sky',1.)
    c2=cv2.medianBlur((cov*255).astype(np.uint8),9 if SC==1 else 5); cov=np.where(pasta|bead|M('EelEye','EelPupil'),cov,c2/255.)
    if BOOK=='': cov=np.where(M('Badge'),np.where(M('BadgeInk'),1.,.0),cov)
    if BOOK in('2','14'): cov=np.where(M('Steel')&~M('SteelTop'),0,cov)      # the sword is white, or it is lost in the dark room
    if D2: cov=np.where(M('Beef'),np.minimum(cov,.34),cov); cov=np.where(pasta,np.minimum(cov,.13),cov)      # noodles stay pale, in any light
    if BL: cov=np.where(pasta,np.minimum(cov,.18),cov); cov=np.where(M('BeamNoodle','BeamCore','TagCard','CardStock'),0,cov)
    if BOOK=='3':      # a black tailcoat with a rim of light, a white shirt, grey hair
        su=M('outfit_toigo_suit','Tailcoat'); cov=np.where(su,np.where(A>.30,0,np.where(cv2.GaussianBlur(A,(0,0),4*max(SC,.4))>.042,.55,1.)),cov); hr=M('hair','eyebrows'); cov=np.where(M('hair'),np.where(V<q[0]*.5,1.,np.where(V<q[2],.34,.13)),cov); cov=np.where(M('CuffLinen','teeth'),0,cov); cov=np.where(M('PastaCore'),.34,cov)
    fur=M('MothFur','Antenna') if BOOK in('4','12') else np.zeros_like(sky)
    if BOOK=='4':
        bl=lambda q,s:cv2.GaussianBlur(q.astype(np.float32),(0,0),max(.6,s*SC)); A1=bl(A,2)
        su=M('outfit_toigo_suit'); cov=np.where(su,np.where(A1>.26,0,np.where(A1>.060,.34,1.)),cov)
        pw=M('Paper')      # striped wallpaper
        if pw.any(): cov=np.where(pw&(A1>np.median(A1[pw])),np.maximum(cov-.28,0),cov)
        if fur.any(): f=bl(V*fur,7)/np.maximum(bl(fur,7),1e-3); cov=np.where(fur,np.where(f<q[0]*.8,.46,np.where(f<q[1],.18,0)),cov)
        cov=np.where(M('Scorch'),np.where(bl(A,1.2)<.045,1.,np.where(bl(A,1.2)<.16,.34,.0)),cov); cov=np.where(pasta,np.minimum(cov,.18),cov); cov=np.where(M('Petal','Pearl','China','Buck'),0.,cov); cov=np.where(M('Black'),1.,cov)
        ge=M('GiantEye')
        if ge.any(): ir=bl(alb[...,1]>alb[...,0]*1.25,2)>.5; cov=np.where(ge,np.where(A1<.03,1.,np.where(ir,np.where(A1<.11,.62,.34),0)),cov)
    if BOOK=='6':
        cov=np.where(scr,np.where(V<q[0]*.45,.62,.34),cov); cov=np.where(M('outfit_male_elegant')&(Al<.30),np.where(V<q[0]*.6,.40,.10),cov); cov=np.where(M('ClinicW'),np.maximum(cov,.11),cov); cov=np.where(M('Silver','SteelB') if pid[0]=='9' else False,0.,cov); cov=np.where(sk6&(Al<.19),np.maximum(cov,.34),cov); cov=np.where(hr,np.where(Al<.055,1.,np.where(Al<.13,.55,.13)),cov); cov=np.where(M('ORtile','WardW')&(A<.40),np.maximum(cov,.40),cov); cov=np.where(pasta,np.minimum(cov,.18),cov)
        cov=np.where(M('Board'),np.where(A>.17,0.,1.),cov); cov=np.where(M('InkF','Blot','SpecK','Tyre'),1.,cov); cov=np.where(M('BlotPaper','PaperF','Chart','Petal','Pearl','MaskPaper','ApronW','UmbY','ChuteW','SignY','Mustard','MustB','PaperHat','Pulse','Plume'),np.where(V<q[0]*.8,.18,0.),cov); cov=np.where(M('MonGlass'),1.,cov)
    if BOOK=='8':      # black uniforms, a night sky a shade lighter than the wood in front of it, a pale label
        cov=np.where(M('outfit_male_casualsuit03','Cap0','CapBand') if p['s'] in('S01','S02','S04','S07') else False,1.,cov); cov=np.where(M('LabelWhite','BadgeGold','CopWhite'),0.,cov); cov=np.where(M('LabelInk','LabelGreen','SackInk','BagInk'),1.,cov); cov=np.where(M('ClearWater','Puddle','LeafS'),0.,cov); cov=np.where(M('Skin')&(A<.02),1.,cov); cov=np.where(M('Terracotta'),np.minimum(cov,.13),cov); cov=np.where(np.isin(oi,[i for i,n in enumerate(on) if n.startswith(('runner_dust','runner_clod'))]),0.,cov); cov=np.where(M('CitySmoke'),.34,cov)
        for k_,v_ in p.get('flat',{}).items(): cov=np.where(M(k_),v_,cov)
        cov=np.where(M('BarkFace'),np.where(cov>.9,1.,np.minimum(cov,.13)),cov); cov=np.where(M('TreeEye'),0.,cov); cov=np.where(M('TreePupil'),1.,cov)      # her face is paler than her trunk
        if p.get('near'): cov=np.where(M('Bark')&(dep<p['near']),0.,cov)
        bk=M('book')
        if bk.any(): cov=np.where(bk,np.where(cv2.GaussianBlur(A,(0,0),max(.5,1.2*SC))<.42,1.,0.),cov)
        if p['s'] in NIGHT: cov=np.where(sky,.30,cov); cov=np.where(M('Turf','Grass')|(M('Bark')&(dep>11)),1.,cov)
    if NC:      # townspeople: everybody's own clothes, stripes, hair and skin; printed things are read off their own paper
        Al=cv2.GaussianBlur(A,(0,0),max(.6,2.*SC)); sk7=M('Skin','skin'); hr=M('hair','eyebrows'); wear=M('outfit_male_casualsuit','outfit_female_casualsuit','outfit_male_elegantsuit','Kit','Cap0'); print7=M('form','book')&~M('books')
        cov=np.where(wear,np.where(Al<.050,1.,np.where(Al<.10,np.where(V<q[0]*.6,.80,.55),np.where(Al<.22,np.where(V<q[0]*.6,.55,.30),np.where(V<q[0]*.8,.34,0)))),cov)
        if BOOK=='7' and pid[:2]=='25': cov=np.where(M('outfit_')&(cov>0)&(cov<.6),np.where(V<q[0]*.6,.13,0.),cov)      # a pale shirt: in grey it looked like his skin
        cov=np.where(sk7&(Al<.022),1.,np.where(sk7&(Al<.19),np.maximum(cov,.34),cov)); cov=np.where(hr,np.where(Al<.055,1.,np.where(Al<.13,.55,.13)),cov)
        cov=np.where(M('Spine'),np.where(A<.06,1.,np.where(A<.17,.50,.16)),cov); cov=np.where(M('LibWood','DarkWood','BookCover'),np.maximum(cov,.55),cov)
        cov=np.where(M('Brass','Lead','DrumHead','MegaW','Crumb','Plaque','Lint','Spark','Paper','ChipBag','DrumRed','MegaR','ConeCap','SawOrange','BadgeGold','Gold'),np.where(V<q[0]*.5,.18,0.),cov); cov=np.where(print7,np.where(A<.30,1.,0.),cov)
        cov=np.where(M('InkF','CrickEye','BtnHole','Beret'),1.,cov); cov=np.where(pasta,np.minimum(cov,.18),cov); cov=np.where(M('CabBlack'),1.,cov); cov=np.where(M('Cone')&~M('ConeRim','ConeCap'),.34,cov)
    if N9:      # everybody's own clothes, black uniforms, printed things read off their own paper
        Al=cv2.GaussianBlur(A,(0,0),max(.6,2.*SC)); sk9=M('Skin','skin'); hr=M('hair','eyebrows'); wear=M('outfit_male_casualsuit','outfit_female_casualsuit','outfit_male_elegantsuit','Kit'); night9=M('price_'); print9=M('price_','chart')
        cov=np.where(wear,np.where(Al<.050,1.,np.where(Al<.10,np.where(V<q[0]*.6,.80,.55),np.where(Al<.22,np.where(V<q[0]*.6,.55,.30),np.where(V<q[0]*.8,.34,0)))),cov)
        cov=np.where(M('outfit_male_casualsuit03','Cap0','CapBand')|(M('outfit_toigo_male_double-breasted_suit')&(Al<.16)),1.,cov); cov=np.where(M('outfit_male_casualsuit03')&(Al>.20),0.,cov); cov=np.where(sk9&(Al<.022),1.,np.where(sk9&(Al<.19),np.maximum(cov,.34),cov)); cov=np.where(hr,np.where(Al<.055,1.,np.where(Al<.13,.55,.13)),cov)
        cov=np.where(M('Brass','Lead','DrumHead','DrumRed','MegaW','MegaR','ConeCap','SawOrange','Lint','Paper','BadgeGold','Gold','CopWhite','TagW','PanelInk','EaselWood','CoatButton'),np.where(V<q[0]*.5,.18,0.),cov); cov=np.where(M('InkF','BtnHole','SackInk','BagInk','CabBlack','MicBlack','Knob2','Lining','BoardWood','BoardBack'),1.,cov); cov=np.where(M('CoatOut'),.62,cov)
        cov=np.where(print9,np.where(night9,np.where(A>.17,0.,1.),np.where(A<.30,1.,0.)),cov); cov=np.where(M('Cone')&~M('ConeRim','ConeCap'),.34,cov); cov=np.where(M('CitySmoke','CityPuff'),.34,cov); cov=np.where(M('MicGrid'),np.where(V<q[0]*.7,.46,.13),cov); cov=np.where(pasta|M('RainGlow'),np.minimum(cov,.13),cov); cov=np.where(M('Panel')&~M('PanelInk','PanelRed'),1.,cov)
        cov=np.where(M('Trench'),np.minimum(cov,.34),cov)      # his coat stays pale, also at night
        # houses, floors and walls are PALE, so that people stand out from them: nothing built is darker than a quarter tone, but for windows and doors. V*2: half of what lay in shadow is lit
        pale=M('Brick','Stone','Tan','Fascia','Awn','Cream','Paint','Kerb','Walk','OWall','OFloor','Ceil','Hall','Wains','OakDoor','LibW','LibF','CityHill')
        vb=np.digitize(cv2.medianBlur(V.astype(np.float32),5)*p.get('pexp',1.5),q); cov=np.where(pale,np.array(p.get('pale',(.24,.17,.10,.05,0.)),np.float32)[vb],cov); cov=np.where(M('Asphalt'),np.array((1.,.46,.30,.13,0.),np.float32)[vb],cov)
        cov=np.where(M('Trench','outfit_toigo_male_double-breasted_suit')&(cov<.3),0.,cov)      # his coat stays white where a wall has dots
        dks=sk9&(Al<.19)&(Al>=.022); cov=np.where(dks,np.where(V<q[0]*.9,.62,.46),cov)      # dark skin is two steps darker than any wall behind it
        ey=M('Eye'); eg=lambda q:cv2.GaussianBlur(cv2.medianBlur(q.astype(np.float32),5),(0,0),max(.6,2*SC)); iris=ey&(eg(alb[...,1]-alb[...,0])>.05) if ey.sum()>4000*SC*SC else np.zeros_like(sky)      # eyes near enough to be drawn: white, a ring, a small black pupil
        if iris.any(): iris=cv2.morphologyEx(iris.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((max(5,int(41*SC)|1),)*2))>0; iris&=ey; cov=np.where(ey,0.,cov); cov=np.where(iris,.13,cov); cov=np.where(iris&(eg(A)<.06),1.,cov)
        cov=np.where(M('ClearWater'),0.,cov)
        for k_,v_ in p.get('flat',{}).items(): cov=np.where(M(k_),v_,cov)
    if BOOK=='10':      # sequins glitter: every one is white, grey or black. Printed papers are read off themselves
        at_=lambda *Q:np.select([V<q[i] for i in range(len(Q)-1)],Q[:-1],Q[-1]); seq_=M('CapSuit','OffSuit','Pad1','Boot1','CopBlack')&~M('BootSole'); paper10=M('tapewrap','map','ticket','photos','label'); scal=np.zeros_like(sky)
        if seq_.any():      # rows of little scales, drawn at the size they have at that distance; metal has no colour of its own in the passes
            yy,xx=np.mgrid[0:H,0:W].astype(np.float32); ds=np.where(seq_,dep,0); u_=max(7. if SC<1 else 16.,p.get('seq',.042)*W/float(np.median(dep[seq_]))); v_=yy/(u_*.62); j_=np.floor(v_); cv_=np.zeros((H,W),np.float32); g_=np.random.default_rng(4).random((64,64)).astype(np.float32)
            for dj in(1,0):      # the row above lies over the one below
                jj=j_-dj; x_=xx/u_+.5*(jj%2); i_=np.floor(x_); d2=np.hypot(x_-i_-.5,(v_-jj)*.62); in_=d2<.60; t_=g_[(jj%64).astype(int),(i_%64).astype(int)]; val=np.where(t_<.07,1.,np.where(t_<.30,.34,0.)); cv_=np.where(in_,val,cv_); scal=np.where(in_,d2>.60-1.7/u_*(1.2 if SC<1 else 1.6),scal)
            cov=np.where(seq_,cv_,cov); scal&=seq_
        cov=np.where(paper10,np.where(A<.17,1.,0.),cov); cov=np.where(M('Feather','ScGold','Fringe','BootSole','Mirror','TapeSide','Clip','Buckle','ScPin','CopWhite'),at_(.18,0.),cov); cov=np.where(M('SandalStrap','BarrelW'),at_(.62,.34,.18),cov); cov=np.where(M('Hoop','SandalSole','VBlack','PoliceInk','Lens','Kit','SpecK','CapBand'),1.,cov); cov=np.where(M('TrenchL','TrenchDk'),np.where(M('TrenchDk'),.34,at_(.24,.10,0.)),cov); cov=np.where(M('Tear'),0.,cov); cov=np.where(M('TieB'),1.,np.where(M('TieDot'),0.,cov)); boa_=cv2.morphologyEx(M('Feather').astype(np.uint8),cv2.MORPH_CLOSE,np.ones((max(5,int(21*SC)|1),)*2))>0; cov=np.where(M('Feather'),at_(.24,.13,0.),cov)
        cov=np.where(M('RadLed'),0.,np.where(M('RadScr'),1.,cov))
        for k_,v_ in p.get('flat',{}).items(): cov=np.where(M(k_),v_,cov)
    if BOOK=='11':      # the park: flat colours, black night, white figures with a little shade
        Al=cv2.GaussianBlur(A,(0,0),max(.6,2.*SC)); sk=M('Skin','skin'); hr=M('hair','eyebrows'); wear=M('outfit_male_casualsuit','outfit_female_casualsuit','outfit_male_elegantsuit'); sh=V<q[0]*.9
        cov=np.where(M('PkW','PkPaper','PkPad','PkRope','PkS','PkFur','PkSteel'),np.where(sh,.13,0.),cov); cov=np.where(M('PkG'),np.where(sh,.62,.34),cov); cov=np.where(M('PkK','PkInk','PkBack'),1.,cov); cov=np.where(M('PkGround'),np.where(sh,.62,p.get('floor',.18)),cov); cov=np.where(M('PkBulb','PkMoon'),0.,cov)
        cov=np.where(wear,np.where(Al<.050,1.,np.where(Al<.10,.55,np.where(Al<.22,.30,np.where(V<q[0]*.7,.18,0)))),cov); cov=np.where(sk&(Al<.19),np.maximum(cov,.30),cov); cov=np.where(hr,np.where(Al<.055,1.,np.where(Al<.13,.55,.13)),cov); cov=np.where(M('Petal','Pearl'),0.,cov); cov=np.where(pasta,np.minimum(cov,.13),cov)
    if BOOK=='13':      # the street by day: a white sky, pale houses with black windows, a grey road. Fire is red
        bl=lambda q,s:cv2.GaussianBlur(q.astype(np.float32),(0,0),max(.6,s*SC)); sh=V<q[0]*.9; far=dep>p.get('far',30)
        for n,v in dict(TnWall=np.where(sh,.24,p.get('wall',0.)),TnTrim=np.where(sh,.18,0.),TnWin=1.,TnGlass=p.get('glass',.13),PkAwn=.34,TnRoad=np.where(sh,.50,p.get('floor',.13)),TnWalk=np.where(sh,.24,0.),PkW=np.where(sh,.13,0.),PkPaper=np.where(sh,.13,0.),PkS=np.where(sh,.34,.13),PkG=np.where(sh,.62,.34),PkBul=0.,PkSlug=np.where(V>q[2],.0,1.),PkTear=0.,PkSmoke=0.,PkMoon=0.,FlW=0.,
            crust=0.,eelwhite=0.,eeliris=.34,eelpupil=1.,eelskin=np.where(sh,.50,.24),eel_skin=np.where(sh,.50,.24),dryfin=.50,flake=0.,gum=.34,tooth=0.,lid=.34,finmale=np.where(bl(A,.8)<.09,np.where(V>q[1],.80,1.),np.where(bl(A,.8)<.26,.34,np.where(sh,.13,0.))),kred=np.where(sh,.62,.34),fishskin=0.,fin_skin=0.,finshoes=1.,mouth=1.,throat=1.,kfr=.80,sdst=.13,ssteel=np.where(sh,.34,.0),s_plate=0.).items(): m_=M(n); cov=np.where(m_,v,cov)      # Mr. Finley: his dark business suit, white shirt and striped tie, and a grey kart, so that only his fire is solid red (Ken, December 31, round 2)
        cov=np.where(M('PkK','PkInk','PkHole','PkBack','srub','sdark'),1.,cov); cov=np.where(pasta,np.minimum(cov,.13),cov)
        for k_,v_ in p.get('flat',{}).items(): cov=np.where(M(k_),v_,cov)
    if BOOK in('17','18','19','20','21','22','23','24','25','26','27','28','29','30'):      # the market and its parking lot by day: white sky, pale walls, a light grey road. Everybody's own clothes
        Al=cv2.GaussianBlur(A,(0,0),max(.6,2.*SC)); sh=V<q[0]*.9; sk=M('Skin','skin'); hr=M('hair','eyebrows'); wear=M('outfit_male_casualsuit','outfit_female_casualsuit','outfit_male_elegantsuit','outfit_female_sportsuit')
        for n,v in dict(TnWall=np.where(sh,.18,p.get('wall',0.)),TnTrim=np.where(sh,.18,0.),TnWin=1.,TnGlass=p.get('glass',.13),TnRoad=np.where(sh,.34,p.get('floor',.05)),TnWalk=np.where(sh,.24,0.),PkW=np.where(sh,.13,0.),PkPaper=np.where(sh,.13,0.),LtW=0.,PkS=np.where(sh,.34,.13),PkG=np.where(sh,.62,.34),PkBul=0.,PkTear=0.,PkWood=np.where(sh,.34,.18),
            LtGrey=np.where(sh,.50,.30),LtPale=np.where(sh,.24,.08),LtCar0=np.where(sh,.18,0.),LtCar2=np.where(sh,.50,.30),Coat=np.where(sh,.13,0.),Horn=np.where(sh,.18,0.),Egg=np.where(sh,.13,0.),ShTile=np.where(sh,.18,p.get('tile',.06)),ShBoard=np.where(sh,.34,.13),ShBack=p.get('back',.24),ShW=np.where(sh,.13,0.),ShL=np.where(sh,.30,.13),ShG=np.where(sh,.50,.34)).items(): cov=np.where(M(n),v,cov)
        cov=np.where(wear,np.where(Al<.050,1.,np.where(Al<.10,.55,np.where(Al<.22,.30,np.where(V<q[0]*.7,.18,0)))),cov); cov=np.where(sk&(Al<.19),np.maximum(np.where(sh,.46,.30),.30),cov); cov=np.where(hr,np.where(Al<.055,1.,np.where(Al<.13,.55,.13)),cov); cov=np.where(M('Petal','Pearl','CopWhite','BadgeGold','TagW','Tag')&~M('TagInk','TagRed'),0.,cov)
        bl_=cv2.GaussianBlur((alb[...,2]-alb[...,0]).astype(np.float32),(0,0),max(.8,3*SC)); cov=np.where(M('DanSuit'),np.where(bl_>p.get('shirt',.035),np.where(sh,.18,0.),np.where(sh,.55,.34)),cov); cov=np.where(M('GuardSuit'),np.where(sh,1.,.72),cov); cov=np.where(M('ToddSuit'),np.where(sh,.24,.0),cov)
        cov=np.where(M('PkK','PkInk','PkBack','LtWire','LtWheel','LtCar1','LtCarW','LtDoor','UEye','ShK','Kit','TagInk'),1.,cov); cov=np.where(pasta,np.minimum(cov,.13),cov); cov=np.where(M('Bill'),np.where(A<.32,1.,0.),cov)
        for k_,v_ in p.get('flat',{}).items(): cov=np.where(M(k_),v_,cov)
    if BOOK in('18','19','20','21','22','23','24','25','26','27','28','29','30'):      # the house by day and the parking lot: pale rooms, so that people stand out. Everybody keeps the tone of their own clothes
        Al=cv2.GaussianBlur(A,(0,0),max(.6,2.*SC)); sk=M('Skin','skin'); hr=M('hair','eyebrows','Tache'); wear=M('outfit_male_casualsuit','outfit_female_casualsuit','outfit_male_elegantsuit'); sh=V<q[0]*.9
        cov=np.where(wear,np.where(Al<.050,1.,np.where(Al<.10,.55,np.where(Al<.22,.30,np.where(V<q[0]*.7,.18,0)))),cov); cov=np.where(sk&(Al<.19),np.maximum(cov,.30),cov); cov=np.where(sk&(Al<.022),1.,cov); cov=np.where(hr,np.where(Al<.055,1.,np.where(Al<.13,.55,.13)),cov)
        cov=np.where(M('Petal','Pearl','ArWhite','ArWater','PaperHat','SackRope','MustB','Mustard'),np.where(sh,.13,0.),cov); cov=np.where(M('ArGrey'),np.where(sh,.62,.34),cov); cov=np.where(M('ArPale','ArRope','SteelB'),np.where(sh,.24,.07),cov); cov=np.where(M('ArBlack','ArChip','SackInk','Beanie'),1.,cov); cov=np.where(M('ArCookie'),np.where(sh,.46,.24),cov); cov=np.where(M('ArLeaf'),.46,cov); cov=np.where(M('Sack')&~M('SackInk','SackRope'),np.where(sh,.34,.13),cov)
        for n,v in dict(HsPapA=.0,HsPapB=.10,HsWood=1.,HsFloor=.13,HsTrim=np.where(sh,.13,0.),HsCeil=.10,HsDoor=.62,HsCloth=np.where(sh,.18,0.),HsRugA=np.where(sh,.80,.62),HsRugB=np.where(sh,.13,0.),HsRugC=np.where(sh,.46,.34),HsCab=np.where(sh,.62,.46),HsGrass=.13,HsPath=0.,HsLeaf=.46,HsSteel=np.where(sh,.30,.08),HsVase=np.where(sh,.18,0.),HsMeat=np.where(sh,.46,.24),HsChina=0.).items(): cov=np.where(M(n),v,cov)      # chapter 16's house
        cov=np.where(M('ChiefSuit'),np.where(V>q[2],.80,1.),cov); cov=np.where(M('LtGhost'),.26,cov)      # LtGhost: the cart that shakes, page 37
        for k_,v_ in p.get('flat',{}).items(): cov=np.where(M(k_),v_,cov)
    if BOOK=='15':      # the subway: pale tiles, pale train, black tunnel. Everything flat, so that people and crimes stand out
        Al=cv2.GaussianBlur(A,(0,0),max(.6,2.*SC)); sk=M('Skin','skin'); hr=M('hair','eyebrows'); sh=V<q[0]*.9; wear=M('outfit_male_casualsuit','outfit_female_casualsuit','outfit_male_elegantsuit','outfit_male_worksuit','outfit_female','outfit_wdg','outfit_toigo_female')
        cov=np.where(wear,np.where(Al<.050,1.,np.where(Al<.10,.55,np.where(Al<.22,.30,np.where(V<q[0]*.7,.18,0)))),cov); cov=np.where(sk&(Al<.19),np.maximum(cov,.30),cov); cov=np.where(sk&(Al>=.19),np.where(V<q[0]*.6,.18,0.),cov); cov=np.where(hr,np.where(Al<.055,1.,np.where(Al<.13,.55,.13)),cov)
        for n,v in dict(SbTile=0.,SbGrout=.24,SbBand=.62,SbFloor=.13,SbCar=np.where(sh,.13,0.),SbStripe=.62,SbIn=0.,SbSeat=.46,SbFl=.24,SbCeil=.07,SbLamp=0.,SbWall=.34,SbEdge=0.,SbRail=np.where(sh,.13,0.),SbStreet=.13,SbHouse=0.,SbWin=.62,SbMapW=0.,SbDark=1.,SbGlassK=1.,PkPaper=0.,PkK=1.,PkInk=1.,PkS=.13,PkG=.34,PkBul=0.,FlW=0.,AtmB=.62,AtmG=.24,AtmD=1.,AtmK=0.,Ceramic=np.where(sh,.13,0.),Ming=np.where(A<.30,.62,0.),LampShade=.24,LampPot=.72,CaneW=0.,CaneK=1.,MaskCloth=1.,Beanie=1.,SnailSkin=np.where(Al>.5,0.,np.where(Al<.03,1.,.24)),SnEyeW=0.,SnPupil=1.,SnIris=.62,Crust=np.where(sh,.46,.18),SackInk=0.,Pastrami=np.where(Al>.35,0.,.30),Nut=.62,CycEye=np.where(A<.12,1.,np.where(A<.30,.30,0.)),BadgeGold=0.,
            dryfin=.5,TnWall=np.where(sh,.24,0.),TnTrim=np.where(sh,.18,0.),TnWin=1.,TnGlass=.13,TnRoad=np.where(sh,.50,.13),TnWalk=np.where(sh,.24,0.),PkHole=1.).items(): cov=np.where(M(n),v,cov)      # Tn: the street in front of the office is chapter 13's
        fr=M('Frog_','Drum_'); cov=np.where(fr,np.where(cov>.9,.46,np.where(cov>.4,.30,cov*.7)),cov); cov=np.where(M('srub','sdark'),1.,cov); cov=np.where(pasta,np.minimum(cov,.13),cov); cov=np.where(M('Trench'),np.where(V<q[0]*.55,.18,0.),cov); cov=np.where(M('Felt'),np.where(V<q[0]*.55,.62,.40),cov); cov=np.where(M('HatBand'),1.,cov); fs=M('outfit_toigo_male'); cov=np.where(fs,np.where(Al<.075,np.where(V>q[1],.80,1.),np.where(V<q[0]*.55,.18,0.)),cov)      # his coat is white, his trousers and the inspector's uniform are dark
        cov=np.where(M('outfit_toigo_male_SuitDart'),np.where(sh,.34,.13),cov); cov=np.where(M('VisorBand'),1.,cov); cov=np.where(M('VisorBrim'),0.,cov); cov=np.where(M('BlindEye'),0.,cov); cov=np.where(M('ScarInk'),1.,cov)      # Lime's visor, Dart's lighter suit and his scar: film14/frogid.py
    if BOOK in('21','22','23','24','25','26','27','28','29','30') and M('SnailSkin','Ming').any():      # the Snail as in chapter 15, and the vase he likes
        for n,v in dict(Ming=np.where(A<.30,.62,0.),MaskCloth=1.,Beanie=1.,SnailSkin=np.where(Al>.5,0.,np.where(Al<.03,1.,.24)),SnEyeW=0.,SnPupil=1.,SnIris=.62,GoldTooth=0.).items(): cov=np.where(M(n),v,cov)
    if BOOK in('15','18','19','20','21','22','23','24','25','26','27','28','29','30') and M('finmale').any():      # Mr. Finley as in chapter 13: his dark business suit and a grey kart, so that only his fire is solid red
        A8=cv2.GaussianBlur(A.astype(np.float32),(0,0),max(.6,.8*SC))
        for n,v in dict(finmale=np.where(A8<.09,np.where(V>q[1],.80,1.),np.where(A8<.26,.34,np.where(V<q[0]*.9,.13,0.))),kred=np.where(V<q[0]*.9,.62,.34),fishskin=0.,fin_skin=0.,finshoes=1.,mouth=1.,throat=1.,kfr=.80,sdst=.13,ssteel=0.,s_plate=0.).items(): cov=np.where(M(n),v,cov)
    if BOOK=='15': cov=np.where(M('Ink2'),0.,cov)      # TICKETS on the inspector's black strip is meant to be read
    if BOOK=='15' and M('ClownSuit').any():      # the Cheeto Clown: one half of his suit is white with black dots, the other black with white dots; a white ruff, a dark wig, and a red nose, so that nobody takes him for anybody else
        A9=cv2.GaussianBlur(A.astype(np.float32),(0,0),max(.6,1.2*SC))
        for n,v in dict(ClownSuit=np.where(A9>.30,0.,1.),wig=np.where(V<q[0]*.7,1.,.62),Ruff=np.where(V<q[0]*.7,.18,0.),Pom=1.,Nose=0.,ShoeRed=1.,Sole=0.).items(): cov=np.where(M(n),v,cov)
    if BOOK=='15':
        for k_,v_ in p.get('flat',{}).items(): cov=np.where(M(k_),v_,cov)
    if p.get('town'):      # the pictures of a volume, where the whole town meets: his coat is white and his trousers black, as in most chapters; the Chief's suit is black
        for n,v in dict(HsPapA=0.,HsPapB=.24,HsWood=1.,HsTrim=0.,HsCab=.46,HsGrass=.13,HsPath=0.,HsLeaf=.34,HsSteel=np.where(V<q[0]*.9,.30,.08),HsRugB=0.,HsRugC=.34,HsVase=0.,HsChina=0.).items(): cov=np.where(M(n),v,cov)      # his house and what is in it
        su=M('ShCoat','Trench'); cov=np.where(su,np.where(cv2.GaussianBlur(A,(0,0),max(.6,2.*SC))<.075,np.where(V>q[1],.80,1.),np.where(V<q[0]*.55,.18,0.)),cov); cov=np.where(M('Moray'),np.minimum(cov,.34),cov)
    if BOOK=='16':      # a home by day: striped paper, a dark door and wainscot, pale people in front of it. The rug, the stove and the yard are flat
        sh=V<q[0]*.9; Al=cv2.GaussianBlur(A,(0,0),max(.6,2.*SC))
        for n,v in dict(HsPapA=.0,HsPapB=.13,HsWood=1.,HsFloor=p.get('floor',.18),HsTrim=np.where(sh,.13,0.),HsCeil=.13,HsDoor=.62,HsCloth=np.where(sh,.18,0.),HsRugA=np.where(sh,.80,.62),HsRugB=np.where(sh,.13,0.),HsRugC=np.where(sh,.46,.34),HsCab=np.where(sh,.62,.46),HsGrass=p.get('grass',.13),HsPath=0.,HsSide=np.where(sh,.13,0.),HsLeaf=.46,HsSteel=np.where(sh,.30,.08),HsVase=np.where(sh,.18,0.),HsMeat=np.where(sh,.46,.24),HsChar=1.,HsChina=0.,PkW=np.where(sh,.13,0.),PkPaper=0.,PkS=np.where(sh,.34,.13),PkG=np.where(sh,.62,.34),PkTear=0.,finmale=np.where(V<q[2],1.,.72),finshoes=1.,mouth=1.,throat=1.,dryfin=.50,Pearl=0.,Petal=0.,Nickel=np.where(V<q[0]*.5,.34,0.)).items(): cov=np.where(M(n),v,cov)
        su=M('outfit_toigo_male_double','Trench'); cov=np.where(su,np.where(Al<.075,np.where(V>q[1],.80,1.),np.where(V<q[0]*.30,.18,0.)),cov)      # his coat is pale, his trousers and the Chief's suit are black
        cov=np.where(M('PkK','PkInk','PkHole','PkBack'),1.,cov); cov=np.where(pasta,np.minimum(cov,.13),cov)
        for k_,v_ in p.get('flat',{}).items(): cov=np.where(M(k_),v_,cov)
    if BOOK=='12':      # Pasta Court by day: pale walls, grey panels, white benches with a line round every board, black robes and uniforms
        bl=lambda q,s:cv2.GaussianBlur(q.astype(np.float32),(0,0),max(.6,s*SC)); Al=bl(A,2.); at_=lambda *Q:np.select([V<q[i] for i in range(len(Q)-1)],Q[:-1],Q[-1]); sk=M('Skin','skin'); hr=M('hair','eyebrows')
        for n,v in dict(Plaster=at_(.18,0.),Ceil=.13,Floor=at_(.18,0.),Walnut=.46,Mahog=.30,Mahog2=.30,Case=1.,Carpet=np.where(A>.2,0.,.13),PewWood=at_(.18,0.),PewEnd=at_(.46,.34,.34),SeatR=.13,SeatG=.13,Oxblood=1.,PedW=at_(.18,0.),Card=0.,Tag=0.,Gilt=1.,Brass=at_(.34,.13,0.),ListPaper=0.,Paper=0.,InkB=1.,WigWool=at_(.34,.13,0.),Lace=at_(.18,0.),outfit_mindfront_kimono=np.where(V>q[2],.72,1.),outfit_toigo_female_double=at_(.80,.62,.46),PastaCore=.34,Beret=1.,CapBand=1.,Cap0=1.,Kit=1.,BadgeGold=0.,Crumb=at_(.18,0.),TagCard=0.,CardStock=0.,Buck=0.,Maw=1.,Lid=.34,LidSkin=.18,Lash=1.,Stalk=.46,Globe=0.).items():
            m_=M(n); cov=np.where(m_,v,cov)
        su=M('outfit_toigo_suit'); cov=np.where(su,np.where(bl(A,1.5)>.26,0,np.where(V>q[1],.55,.80)),cov); wear=M('outfit_male_casualsuit','outfit_female_casualsuit'); cov=np.where(wear,np.where(Al<.10,1.,np.where(Al<.22,.34,np.where(V<q[0]*.8,.18,0.))),cov)
        cov=np.where(hr,np.where(Al<.055,1.,np.where(Al<.13,.55,.13)),cov); cov=np.where(sk&(Al<.19),np.maximum(cov,.34),cov); cov=np.where(M('MothEye'),np.where(A<.02,1.,.18),cov); cov=np.where(M('Beef'),at_(1.,.80,.62),cov); cov=np.where(pasta,np.minimum(cov,.13),cov)
        if fur.any(): f=bl(V*fur,7)/np.maximum(bl(fur,7),1e-3); cov=np.where(fur,np.where(f<q[0]*.8,.34,np.where(f<q[1],.13,0)),cov)
        ge=M('GiantEye'); A1=bl(A,2)
        if ge.any(): ir=bl(alb[...,1]>alb[...,0]*1.25,2)>.5; cov=np.where(ge,np.where(A1<.03,1.,np.where(ir,np.where(A1<.11,.62,.34),0)),cov)
        wp=M('warrant'); cov=np.where(wp,np.where(A<.30,1.,0.),cov)
    if BOOK=='14':      # the frogs' things and their dreams: flat tones, so that people stand out
        Al=cv2.GaussianBlur(A,(0,0),max(.6,2.5*SC)); sk=M('Skin','skin'); sh=V<q[0]*.9
        fr=M('Frog_','Drum_'); cov=np.where(fr,np.where(cov>.9,.46,np.where(cov>.4,.30,cov*.7)),cov); cov=np.where(M('FrogGun'),1.,cov); cov=np.where(M('Nickel'),np.where(V<q[0]*.5,.34,0.),cov); cov=np.where(M('Napkin','FrogGrip','SteelFork','Crumb','permit','CapInk','ChipWhite','NaanDough','ShopBrass','ShopLead'),0.,cov); cov=np.where(M('NaanChar'),.62,cov); cov=np.where(M('outfit_toigo_male_SuitDart'),np.where(sh,.34,.13),cov); cov=np.where(M('VisorBand'),1.,cov); cov=np.where(M('VisorBrim'),0.,cov); cov=np.where(M('BlindEye'),0.,cov); cov=np.where(M('ScarInk'),1.,cov); cov=np.where(M('Crust'),np.where(sh,.46,.18),cov); cov=np.where(M('CapLoose'),np.where(sh,1.,.72),cov); cov=np.where(M('CapBandL'),1.,cov); cov=np.where(M('CaseAl'),np.where(sh,.18,0.),cov); cov=np.where(M('Foam'),.8,cov)
        cov=np.where(M('hair','eyebrows'),np.where(Al<.10,1.,np.where(Al<.3,.46,.0)),cov); cov=np.where(sk&(Al<.19),np.maximum(cov,.30),cov); cov=np.where(M('Hill','Dry','Far'),np.minimum(cov,.18),cov); cov=np.where(M('Asphalt','Walk','Con'),np.minimum(cov,.18),cov); cov=np.where(M('Brick'),np.minimum(cov,.30),cov)
    if BOOK=='fp':      # daylight: walls with a little tone, a black suit with a white shirt, dark hair
        Al=cv2.GaussianBlur(A,(0,0),max(.6,2.5*SC)); sk=M('Skin','skin'); at_=lambda *Q:np.select([V<q[i] for i in range(len(Q)-1)],Q[:-1],Q[-1])
        for n,v in dict(outfit_toigo_suit=at_(1.,1.,1.,.72),KidShirt=at_(.18,0),outfit_female_elegant=at_(.34,.13,0),outfit_male_worksuit=at_(.34,.13,.13),TriBlack=np.where(Gz>.5,.55,1.),KitW=at_(.34,.18,.11),GymW=at_(.34,.18,.0),Backdrop=at_(.46,.34,.18),Cabinet=.46,CabDoor=.34,Counter=0.,TableW=at_(.18,0.),PicFrameB=1.,FridgeW=at_(.18,0)).items(): cov=np.where(M(n),v,cov)
        cov=np.where(M('hair','eyebrows'),np.where(Al<.10,1.,.62),cov); cov=np.where(sk&(Al<.19)&(alb[...,2]<alb[...,0]),at_(.62,.46,.34),cov); cov=np.where(M('Milk','Cereal','Paper','Banner','SoftBox','Flashbox','MopString','ClockW'),0.,cov)
    cov=cov.astype(np.float32)
    if p.get('fade'):   # gradient tone to white, for a mood background
        pass
    hi=(Gz>np.where(bead,.35,p.get('spec',1.6)))&(shell|bead|M('Bakelite','Gun','Nickel','Steel','Knob')); hi=cv2.medianBlur(hi.astype(np.uint8)*255,5)>127; cov[hi]=0; cov[bead&~hi]=1
    # ---- lines
    iz=1/np.maximum(dep,.05); iz[sky]=0
    def step(a,f):
        o=np.zeros((H,W),np.float32)
        for dy,dx in((0,1),(1,0)): b=np.roll(a,(-dy,-dx),(0,1)); o=np.maximum(o,f(a,b))
        return o
    lap=lambda ax:np.abs(np.roll(iz,1,ax)+np.roll(iz,-1,ax)-2*iz)*np.minimum(dep,60); dl=np.maximum(lap(0),lap(1)); depth=dl>p.get('dl',.018)
    ido=step(oi,lambda a,b:(a!=b)); idm=step(mi,lambda a,b:(a!=b))
    n=cv2.GaussianBlur(nm,(0,0),1.0); n/=np.linalg.norm(n,axis=2,keepdims=True)+1e-6; cr=np.maximum(1-(n*np.roll(n,-2,0)).sum(2),1-(n*np.roll(n,-2,1)).sum(2)); crease=(cr>np.where(shell,.05,p.get('crease',.16)))&~tex&~pasta
    if SC==1:
        n3=cv2.GaussianBlur(nm,(0,0),3.5); n3/=np.linalg.norm(n3,axis=2,keepdims=True)+1e-6; n3=cv2.GaussianBlur(np.maximum(1-(n3*np.roll(n3,-8,0)).sum(2),1-(n3*np.roll(n3,-8,1)).sum(2)),(0,0),1.); crease|=(np.roll(n3,(4,4),(0,1))>.075)&shell&~np.isin(oi,[i for i,n in enumerate(on) if n.startswith(('feelers','legs','lid'))])
    if p.get('sky',1.)<.9 or (BOOK=='8' and p['s'] in NIGHT): crease&=~sky
    As=cv2.GaussianBlur(A,(0,0),1.); al=np.maximum(np.abs(As-np.roll(As,-2,0)),np.abs(As-np.roll(As,-2,1)))>.10; al&=~(tex|shell|pasta|mo)
    if SC==1 and BOOK not in('13','14'): al&=~M('CardEdge')      # the edges of a deck are many thin stripes: at print size each one gave a line, and the deck went black
    if SC==1 and BOOK not in('13','14'):      # printed lines on cloth and skin that the step of two pixels misses near by, where the picture on them is soft: the same step as in the small roughs, only where there is no line yet. Not on frogs, whose skin and eyes are blotchy
        k9=lambda q,n:cv2.dilate(q.astype(np.uint8),np.ones((n,n)))>0
        g_=cv2.GaussianBlur(A,(0,0),2.5); gx,gy=[np.abs(np.roll(g_,-3,a)-np.roll(g_,2,a)) for a in(1,0)]; al2=k9(((gx>.045)&(gx>=gy*.7)&(gx>=cv2.dilate(gx,np.ones((1,7)))))|((gy>.045)&(gy>=gx*.7)&(gy>=cv2.dilate(gy,np.ones((7,1))))),3)
        k_,l_,s_,c_=cv2.connectedComponentsWithStats(al.astype(np.uint8)); ln_=np.maximum(s_[:,2],s_[:,3])>=60; ln_[0]=False; al2&=~k9(ln_[l_],11)&~(tex|shell|pasta|mo|M('Frog','CardEdge','Pastrami','Skin','CycEye')); k_,l_,s_,c_=cv2.connectedComponentsWithStats(al2.astype(np.uint8)); hi_=np.zeros(k_,bool); hi_[np.unique(l_[(np.maximum(gx,gy)>.085)&al2])]=True; hi_[0]=False; al|=(hi_&(np.maximum(s_[:,2],s_[:,3])>=90))[l_]      # a faint stretch counts where it goes on from a clear one. Not on frogs, skin and meat, which are blotchy
        al|=M('CycEye')&(np.maximum(gx,gy)>.10)      # the dark ring of his eye
    fgd=p.get('split',3.2); near=dep<fgd
    on_=lambda *q:np.isin(oi,[i for i,n in enumerate(on) if n and n.startswith(q)]); thin=on_('feelers','legs'); thin=thin|(cv2.dilate(thin.astype(np.uint8),np.ones((3,3)))>0); sil=(dl>.10)&~pasta&~thin; line=lambda m,s,t:cv2.GaussianBlur(m.astype(np.float32),(0,0),s)>t
    fine=(depth|(ido>0)|(idm>0)|crease|al); lw=p.get('lw',1.)
    I=np.zeros((H,W),bool); I|=line(fine&~near&~pasta,FAR[0]*lw,FAR[1]); I|=line(fine&near&~pasta&~thin,1.6*lw,.13); I|=line(((ido>0)|(dl>.03))&thin,FEEL[0]*lw,FEEL[1]); I|=line(sil&near,2.6*lw,.13)
    I|=line(((dl>.006)|(cr>.35))&pasta,(1.4 if D2 and SC==1 else .8)*lw,p.get('pl',.22 if D2 and SC==1 else .30))
    if D2: I|=line((ido>0)&pasta,(2.0 if SC==1 else 1.15)*lw,.15); I|=line(cv2.dilate((ido>0).astype(np.uint8)*~pasta,np.ones((3,3)))*pasta,(3.2 if SC==1 else 2.)*lw,.12); mt=M('Beef'); I|=line((ido>0)&(cv2.dilate(mt.astype(np.uint8),np.ones((5,5)))>0),(4. if SC==1 else 2.6)*lw,.10)      # any two noodles that touch belong to different objects
    if M('Rv').any():      # the seven-shot revolver, revolver.py: pale steel in every light, the cylinder's faces darker, white bullets, black holes
        rs=V<q[0]*.55; cov=np.where(M('RvSteel'),np.where(rs,.34,.0),cov); cov=np.where(M('RvCrane'),np.where(rs,.62,.24),cov); cov=np.where(M('RvFace'),.46,cov); cov=np.where(M('RvBrass'),0.,cov); cov=np.where(M('RvDark','Bore'),1.,cov)
    if BL: bm=M('BeamNoodle','BeamCore'); I&=~bm; I|=bm&(line(bm&(ido>0),.8*lw,.42)|line(bm&(dl>.03),.7*lw,.5)) if bm.any() else False
    I[glow&M('Neon')]=False
    if BOOK=='15': I&=~M('Ink2')
    I&=~(M('Scorch') if BOOK=='4' else np.zeros_like(sky))
    if BOOK=='6': I&=~(cv2.dilate(M('InkF','InkW','Board','Blot','Pulse','SignY').astype(np.uint8),np.ones((7,7)))>0)&~(M('BlotPaper')&(cv2.dilate(M('Blot').astype(np.uint8),np.ones((9,9)))>0))
    if BOOK=='8': I&=~(cv2.dilate(M('LabelInk','LabelRed','SackInk','BagInk','book').astype(np.uint8),np.ones((max(9,int(17*SC)),)*2))>0)&~(M('LabelWhite')&(cv2.dilate(M('LabelGreen').astype(np.uint8),np.ones((5,5)))>0))
    if BOOK=='11': I&=~(M('Pk')&~M('PkGround')&(dep>p.get('thin',11)))      # far rides are white and red on the night; an outline would eat them
    if BOOK=='11': I&=~(cv2.dilate(M('PkInk').astype(np.uint8),np.ones((max(5,int(9*SC)),)*2))>0)
    if BOOK=='16': I&=~(cv2.dilate(M('PkInk').astype(np.uint8),np.ones((max(13,int(24*SC)),)*2))>0)
    if BOOK=='13':
        I&=~(cv2.dilate(M('PkInk').astype(np.uint8),np.ones((max(5,int(9*SC)),)*2))>0); fw=M('FlW')|M('FlR'); I&=~(cv2.erode(fw.astype(np.uint8),np.ones((3,3)))>0); I|=line(M('FlW')&(idm>0),1.4*lw,.13)
    if BOOK in('17','18','19','20','21','22','23','24','25','26','27','28','29','30'): I&=~(cv2.dilate(M('PkInk','PkInkR','TagInk','LtW').astype(np.uint8),np.ones((max(7,int(29*SC)|1),)*2))>0); I&=~M('LtWire','LtGhost')&~(M('Bill')&~(ido>0))
    if BOOK=='15':
        I&=~(cv2.dilate(M('PkInk','SackInk','CapInk').astype(np.uint8),np.ones((max(7,int(21*SC)),)*2))>0); fw=M('FlW')|M('FlR'); I&=~(cv2.erode(fw.astype(np.uint8),np.ones((3,3)))>0); I|=line(M('FlW')&(idm>0),1.4*lw,.13)
    if NC: I&=~(cv2.dilate(M('InkF','BagInk').astype(np.uint8),np.ones((5,5)))>0)&~(M('form','book')&~M('books'))
    if BOOK=='12': I&=~(cv2.dilate(M('InkB','Gilt').astype(np.uint8),np.ones((5,5)))>0)&~M('warrant')
    if BOOK=='14': I&=~M('permit')|(ido>0)
    if N9:
        I&=~(cv2.erode(M('hair').astype(np.uint8),np.ones((max(3,int(9*SC)|1),)*2))>0)      # hair is made of cards: no lines inside it
        if iris.any(): ii=cv2.erode(ey.astype(np.uint8),np.ones((max(3,int(9*SC)|1),)*2))>0; I&=~ii; g_=iris.astype(np.uint8); I|=ii&(cv2.morphologyEx(g_,cv2.MORPH_GRADIENT,np.ones((max(3,int(13*SC)|1),)*2))>0)
        cw=(cv2.boxFilter(M('ClearWater').astype(np.float32),-1,(max(5,int(31*SC)|1),)*2)>.085).astype(np.uint8); cw=cv2.drawContours(np.zeros_like(cw),cv2.findContours(cw,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],-1,1,-1) if cw.any() else cw; I&=~(cw>0); I|=(cv2.dilate(cw,np.ones((max(3,int(13*SC)|1),)*2))>0)&(cw==0)      # drops of sweat: white, with a line round them
    if N9 and p.get('fear'): I&=~(cv2.dilate(M('eyebrows').astype(np.uint8),np.ones((max(3,int(45*SC)|1),)*2))>0)      # his brows are drawn on the page, tilted up in the middle
    if BOOK=='10':      # no lines inside the feathers, nor round small print
        I|=scal; g_=lambda q,n:q(boa_.astype(np.uint8),np.ones((max(3,int(n*SC)|1),)*2))>0; I&=~(g_(cv2.erode,13)&~((ido>0)&~M('Feather'))); I&=~(cv2.dilate(M('PoliceInk','RadLed').astype(np.uint8),np.ones((max(3,int(9*SC)|1),)*2))>0)
    if N9: I&=~(cv2.dilate(M('TagInk','SackInk','BagInk','PanelInk','PanelRed').astype(np.uint8),np.ones((max(5,int(11*SC)),)*2))>0)&~print9
    if BL: I&=~(cv2.dilate(M('CardInk','TagInk','DoorInk').astype(np.uint8),np.ones((5,5)))>0)
    if fur.any(): I&=~(cv2.erode(fur.astype(np.uint8),np.ones((5,5)))>0); I|=line((dl>.035)&fur,.8*lw,.42)
    # where it is black, lines turn white so shapes still read
    dark=cov>=.97; dk=cv2.erode(dark.astype(np.uint8),np.ones((7,7)))>0; wl=line((depth|(ido>0)|crease)&~pasta,WHITE[0],WHITE[1])&dk&~sky; I&=~dk
    if BOOK=='15' or (BOOK in('17','18','19','20','21','22','23','24','25','26','27','28','29','30') and SC==1): wl&=~(cv2.dilate(M('PkInk').astype(np.uint8),np.ones((5,5)))>0)
    if not p.get('wl',1): wl[:]=False
    if p.get('felt'): cov=np.where(M('Felt')&~dark,.02,cov)      # a white hat against a grey wall
    K=screen(H,W,cov,p.get('pitch',7)*2); K=np.where(dark,1,K); K=np.where(cov<=.01,0,K); K=np.where(I,1,K); K=np.where(wl,0,K)
    if BOOK in('2','14'):
        from seams import seams; K=np.where(cv2.dilate(seams(alb,oi,M('outfit'),k=max(.45,SC)).astype(np.uint8),np.ones((3,3)))>0,1,K)
    K=K.astype(np.float32)
    # ---- the one colour: red
    cl=M('Cloth')
    red=np.zeros((H,W),np.float32); rm=(shell|(M('Tongue')&~pasta)|M('Sauce','Tomato','SauceS')|(M('fire_hydrant')&(BOOK=='5')&D2))
    if rm.any(): rc=np.where(V<q[3]*p.get('rhi',9. if BOOK in('16','17','18','19','20','21','22','23','24','25','26','27','28','29','30') else 1.7),1.,np.where(V<q[3]*2.2,.6,.2)).astype(np.float32); red=np.where(rm,screen(H,W,rc,p.get('pitch',7)*2,75),0); red=np.where(hi,0,red); K2=np.where(I|(rm&(V<q[0]*.62)&~thin&~M('Tongue')),1,0); K=np.where(rm,np.where(wl,0,K2),K)
    if BOOK=='4': red=np.where(M('RedFelt','Wine')&~M('WineGlass'),np.where(V<q[0],1.,1.),red); K=np.where(M('RedFelt'),np.where(I,1,0),K); ve=M('GiantEye')&(cv2.GaussianBlur(alb[...,0]-alb[...,1],(0,0),max(.6,1.5*SC))>.16); red=np.where(ve,1,red)
    if BOOK=='4': bk=(M('Black')|(M('Skin')&(A<.02))).astype(np.uint8); bk=cv2.morphologyEx(bk,cv2.MORPH_CLOSE,np.ones((5,5))); K=np.where(bk>0,1,K); red=np.where(bk>0,0,red)      # the other one is a pure silhouette
    if BOOK=='6':
        rd=M('RedFelt','CartRed','RockR','ChuteR','UmbR','ApronR','HatStripe','KetB','SpecR','Sausage','Plume9','Bag','outfit_toigo_halter','Drip'); red=np.where(rd,1,red); K=np.where(rd,np.where(I|((V<q[0]*.35)&~M('Plume')),1,0),K); K=np.where(M('InkW')|(M('Pearl') if p.get('stars') else False),0,K)
        if p.get('stars'):
            g=np.random.default_rng(3); st=np.zeros((H,W),np.uint8)
            for x,y,s in zip(g.uniform(0,W,p['stars']),g.uniform(0,H,p['stars']),g.uniform(0,1,p['stars'])): cv2.circle(st,(int(x),int(y)),max(1,int((2+9*s**6)*SC)),1,-1,cv2.LINE_AA)
            K=np.where((st>0)&sky,0,K)
    if BOOK=='11':
        rd=M('PkR','PkInkR','RedFelt','outfit_toigo_halter'); red=np.where(rd,1,red); K=np.where(rd,np.where(I|((V<q[0]*.30)&~M('PkInkR')),1,0),K); K=np.where(wl&rd,0,K)
        g=np.random.default_rng(len(pid)*7+w); st=np.zeros((H,W),np.uint8)
        for x,y,s in zip(g.uniform(0,W,p.get('stars',70)),g.uniform(0,H,p.get('stars',70)),g.uniform(0,1,p.get('stars',70))): cv2.circle(st,(int(x),int(y)),max(1,int((3+7*s**5)*SC)),1,-1,cv2.LINE_AA)
        K=np.where((st>0)&sky,0,K)
    if BOOK in('15','18','19','20','21','22','23','24','25','26','27','28','29','30'): fh=M('fishskin','fin_skin'); red=np.where(fh,np.where(cv2.GaussianBlur((alb[...,2]/np.maximum(alb[...,0],1e-3)).astype(np.float32),(0,0),max(.6,3*SC))<p.get('belly',.17),screen(H,W,np.full((H,W),.50,np.float32),p.get('pitch',7)*2,75),0),red)      # Mr. Finley's head, as in chapter 13
    if BOOK in('17','18','19','20','21','22','23','24','25','26','27','28','29','30'):      # red is him, his apron, prices, ketchup, the awnings and the unicorn's mane
        rd=M('PkR','PkInkR','LtRed','LtApron','UHair','RedFelt','ShR','TagRed','Suit'); red=np.where(rd,1,red); K=np.where(rd,np.where(I|((V<q[0]*.22)&~M('PkInkR')),1,0),K); K=np.where(M('LtWire','UEye'),np.where(M('UEye')&(Gz>1.2),0,1),K)
    if BOOK=='17': rd=M('outfit_toigo_halter'); red=np.where(rd,1,red); K=np.where(rd,np.where(I|(V<q[0]*.30),1,0),K); K=np.where(wl&rd,0,K)      # her dress
    if BOOK=='13':      # red is the fire, the eel's suit and Shrimp Detective. Mr. Finley's head is red in dots with a white belly, or it is lost in the fire
        fh=M('fishskin','fin_skin','finfin','fish'); red=np.where(fh,np.where(cv2.GaussianBlur((alb[...,2]/np.maximum(alb[...,0],1e-3)).astype(np.float32),(0,0),max(.6,3*SC))<p.get('belly',.17),screen(H,W,np.full((H,W),.50,np.float32),p.get('pitch',7)*2,75),0),red)
        rd=M('FlR','PkR','PkInkR','RedFelt')|(M('suit')&~M('suitx')); red=np.where(rd,1,red); K=np.where(rd,np.where(I|((V<q[0]*.30)&~M('FlR','PkInkR')),1,0),K); K=np.where(wl&rd,0,K); K=np.where(M('FlW')&~I,0,K)
    if BOOK in('18','19','20','21','22','23','24','25','26','27','28','29','30'):      # red is him, her dress and hat, the crayon, the apron and the jar's lid
        rd=M('ArRed','outfit_toigo_halter','ApronR','KetB'); red=np.where(rd,1,red); K=np.where(rd,np.where(I|(V<q[0]*.30),1,0),K); K=np.where(wl&rd,0,K); I0=cv2.dilate(M('PkInkR').astype(np.uint8),np.ones((max(3,int(7*SC)),)*2))>0; K=np.where(I0&M('ArWhite'),0,K)
    if BOOK in('18','19','20','21','22','23','24','25','26','27','28','29','30') and M('FlR').any(): rd=M('FlR')|(M('suit')&~M('suitx')); red=np.where(rd,1,red); K=np.where(rd,np.where(I|((V<q[0]*.30)&~M('FlR')),1,0),K); K=np.where(wl&rd,0,K); K=np.where(M('FlW')&~I,0,K); red=np.where(M('FlW'),0,red)      # Mr. Finley, as she remembers him
    if BOOK=='15':      # red is him, and crime: the sack, a frog's tongue, the cash machine. And Mr. Finley's fire, and the clown's nose
        rd=M('Nose','FlR','PkR','PkInkR','RedFelt','Sack','AtmB',*(('outfit_toigo_halter',) if p.get('town') else ()))&~M('SackInk'); red=np.where(rd,1,red); K=np.where(rd,np.where(I|((V<q[0]*.25)&~M('FlR','PkInkR','AtmB')),1,0),K); K=np.where(wl&rd,0,K); K=np.where((M('FlW')&~I)|M('SackInk'),0,K); red=np.where(M('SackInk'),0,red)
        ms=M('Pastrami','Ham')
        if ms.any(): As_=cv2.GaussianBlur(A,(0,0),max(.6,2*SC)); fat=ms&(As_>np.percentile(As_[ms],72)); red=np.where(ms&~fat,1,red); K=np.where(ms,np.where(I,1,0),K)
    if BOOK=='15' and M('ScarInk').any(): sc=M('ScarInk'); e_=max(5,int(22*SC)|1); rg_=(cv2.dilate(sc.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(e_,e_)))>0)&~sc&M('Frog_'); K=np.where(sc,1,np.where(rg_,0,K))      # Dart's scar: a black cut with a white edge
    if BOOK=='16':      # red is him, his apron, her hat and dress, the vase's bands, the ball, the tie and the ketchup
        rd=M('PkR','PkInkR','RedFelt','outfit_toigo_halter','fishskin','fin_skin'); red=np.where(rd,1,red); K=np.where(rd,np.where(I|((V<q[0]*.30)&~M('PkInkR')),1,0),K); K=np.where(wl&rd,0,K)
    if BOOK=='8':      # his bullet, the noisy man's things, the last word on the label, and the fire
        rd=M('RipeBrass','RipeLead','LabelRed','Brass','Lead','DrumRed','ConeCap','MegaR','FireSkin','FireBall'); red=np.where(rd,1,red); K=np.where(rd,np.where(I&~M('FireSkin','FireBall'),1,0),K); red=np.where(M('FireCore'),0,red); K=np.where(M('FireCore'),0,K); fb=M('FireBall')
        if fb.any(): e=cv2.GaussianBlur(E,(0,0),max(.8,3*SC)); lo,hi_=np.percentile(e[fb],(28,72)); red=np.where(fb&(e>hi_),0,red); K=np.where(fb&(e<lo),1,K)
        if p['s'] in('S01','S35'):      # his T-shirt
            te=M('outfit_male_casualsuit04'); red=np.where(te,1,red); K=np.where(te,np.where(I|(V<q[0]*.35),1,0),K)
        if bk.any(): rr=cv2.GaussianBlur(alb[...,0]-alb[...,1],(0,0),max(.6,2*SC)); red=np.where(bk&(rr>.12),1,red); K=np.where(bk&(rr>.12),0,K)
        if p['s'] in('S48','S49','S50','S51') and sky.any():      # the glow over the burning city
            y=np.mgrid[0:H,0:W][0]; hz=np.percentile(y[sky],97); g=np.clip(1-(hz-y)/(.62*H),0,1)**1.5*.85; dots=screen(H,W,g.astype(np.float32),p.get('pitch',7)*2); red=np.where(sky,dots,red); K=np.where(sky,1-dots,K)
    if NC:      # red is noise: the crisps, his whole band and his shirt, the loud shirt's flowers, the red ink on the forms
        ra=cv2.GaussianBlur((alb[...,0]-alb[...,1]).astype(np.float32),(0,0),max(.6,1.2*SC)); rb=(alb[...,0]-alb[...,2]).astype(np.float32); rd=M('ChipBag','DrumRed','MegaR','ConeCap','SawOrange')|(M('outfit_male_casualsuit')&(ra>.42))|(print7&(ra>.30)); red=np.where(rd,1,red); K=np.where(rd,np.where(I|((V<q[0]*.30)&~M('ChipBag')&~print7),1,0),K); sh_=M('outfit_male_casualsuit04')&(cv2.GaussianBlur(alb[...,0].astype(np.float32),(0,0),max(.6,1.2*SC))>.75); sh_=sh_&(BOOK=='7'); red=np.where(sh_|M('BagInk'),0,red); K=np.where(M('BagInk')|sh_,0,K)      # SHHH, white on his red shirt
    if BOOK=='10':      # hot pink is red in dots. Red ink, the strings on the map, the propeller cap
        pk_=M('OffSuit','Boot1.44','Pad1.44','CopBlack','RadioP','BootSole1.44','BumBag'); ra=cv2.GaussianBlur((alb[...,0]-alb[...,1]).astype(np.float32),(0,0),max(.6,1.0*SC)); red=np.where(pk_,screen(H,W,np.full((H,W),.42,np.float32),p.get('pitch',7)*2,75),red); K=np.where(M('OffSuit','Boot1.44','CopBlack')&(cov<.5)&(~I),0,K)
        K=np.where(M('outfit_male_casualsuit05')&(ra<=.30),np.where(I,1,0),K)
        rd=paper10&~M('tapewrap')&(ra>.25)&(alb[...,2]<.55); red=np.where(rd,1,red); K=np.where(rd,0,K); K=np.where(paper10&~rd,(cv2.GaussianBlur(A,(0,0),.7)<.17)*1.,K); K=np.where(M('tapewrap')&(ido>0),1,K); rb=M('Bean0','SpecR')|(M('outfit_male_casualsuit05')&(ra>.30)); red=np.where(rb,1,red); K=np.where(rb,np.where(I,1,0),K)
        if p['s'] in('S15','S16','S18','S22','S23'): so_=M('Skin')&((alb[...,1]-alb[...,0])>.10); K=np.where(so_,1,K)      # the green stripes of the bait's socks
        so_=(np.mgrid[0:H,0:W][0]>p.get('socks',9)*H)&M('Skin')&(alb[...,0]>.2)&(alb[...,1]<.22*alb[...,0])&(alb[...,2]<.22*alb[...,0]); red=np.where(so_,1,red); K=np.where(so_,0,K)      # the red stripes of the first victim's: `socks` in a panel is how far down the picture they start
        td=M('Tear')
        if td.any(): e_=lambda q,n:cv2.dilate(q.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(max(3,int(n*SC)|1),)*2))>0; t1=e_(td,p.get('tear',22)); t2=e_(t1,p.get('tear',22)*.8)&~t1; red=np.where(t1|t2,0,red); K=np.where(t1,0,np.where(t2,1,K))      # tears are white, with a line round them, and wider than the film's
    if BOOK=='12':
        gr=M('Gilt'); K=np.where(gr,1,K); ve=M('GiantEye')&(cv2.GaussianBlur(alb[...,0]-alb[...,1],(0,0),max(.6,1.5*SC))>.16); red=np.where(ve,1,red); wr=M('warrant')&(cv2.GaussianBlur((alb[...,0]-alb[...,1]).astype(np.float32),(0,0),max(.6,1.2*SC))>.30); red=np.where(wr,1,red); K=np.where(wr,0,K)
    blue=np.zeros((H,W),bool)
    if N9 and iris.any(): K=np.where(iris&(eg(A)<.10),1,K)
    if N9 and p.get('fear') and iris.any():      # drawn eyes for a fright: all white, with a tiny ring and a pin of a pupil
        n_,lb_,st_,ce_=cv2.connectedComponentsWithStats(iris.astype(np.uint8)); K=np.where(cv2.erode(ey.astype(np.uint8),np.ones((max(3,int(9*SC)|1),)*2))>0,0,K).astype(np.float32); K=np.ascontiguousarray(K)
        for j_ in range(1,n_):
            if st_[j_,4]<.2*st_[1:,4].max(): continue
            R_=st_[1:,2:4].max()/2; c_=tuple(int(round(v)) for v in ce_[j_]); e_=np.zeros((H,W),np.uint8); cv2.circle(e_,c_,int(R_*.60),1,max(2,int(R_*.10)),cv2.LINE_AA); cv2.circle(e_,c_,int(R_*.24),1,-1,cv2.LINE_AA); K=np.where((e_>0)&ey,1,K)
    if N9: K=np.where(cw>0,0,K)
    if (N9 or BOOK in('17','18','19','20','21','22','23','24','25','26','27','28','29','30')):      # `face` in a panel: a face drawn by its form, not by the light in the scene. {material: tone of the skin}; finer dots than any wall, black features, white eyes and lights
        for k_,t_ in p.get('face',{}).items():
            fm=np.isin(mi,[i for i,n in enumerate(names) if n==k_]); u_=(max(.45,SC))*p.get('fs',1.); g_=lambda q,s:cv2.GaussianBlur(q.astype(np.float32),(0,0),max(.5,s*u_)); suf=k_[4:]; own=lambda *q:np.isin(mi,[i for i,n in enumerate(names) if n in[x+suf for x in q]])
            if not fm.any(): continue
            wt=np.maximum(g_(fm,3.),1e-3); ns=np.stack([g_(nm[...,c]*fm,3.)/wt for c in range(3)],2); ns/=np.linalg.norm(ns,axis=2,keepdims=True)+1e-6; ld=np.array(p.get('flight',(-.45,.55,.70)),np.float32); ld/=np.linalg.norm(ld)
            if p.get('fdbg'): print(pid,k_,[np.percentile(ns[fm][:,c],(5,50,95)).round(2) for c in range(3)])
            nl=(ns*ld).sum(2); lo,hi2=p.get('fcut',(.18,.93)); tone=np.where(nl<lo,min(1.,t_*1.9 if t_ else .18),t_); tone=np.where(nl>hi2,0.,tone)
            wA=np.maximum(g_(fm,22.),1e-3); base=g_(A*fm,22.)/wA; rel=g_(A*fm,1.2)/np.maximum(g_(fm,1.2),1e-3)/np.maximum(base,1e-3);
            ey_=own('Eye'); yy=np.mgrid[0:H,0:W][0]
            if t_ and ey_.any():      # on dark skin: no white light below the eyes, so the lips never turn white; they are a step darker than the skin
                r_,c_=np.where(ey_); ew_=max(6,np.percentile(c_,98)-np.percentile(c_,2)); yb=np.median(r_)+1.1*ew_; tone=np.where((tone==0)&(yy>yb),t_,tone); bg=g_(alb[...,2]*fm,1.8)/np.maximum(g_(alb[...,1]*fm,1.8),1e-4); inn=cv2.erode(fm.astype(np.uint8),np.ones((max(3,int(9*u_)|1),)*2))>0
                lip=inn&(yy>yb)&(yy<yb+3.2*ew_)&(bg>np.median(bg[fm])*p.get('flip',1.16)); lip=cv2.morphologyEx(lip.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3)))>0; tone=np.where(lip,.62,tone)
            tone=np.where(rel<p.get('fdark',.55),1.,tone); tone=np.where((tone>.97)|(tone<.01),tone,g_(tone,.8))
            kf=screen(H,W,tone.astype(np.float32),p.get('pitch',7)*(p.get('fpitch',.85) if SC<1 else 1.4)); kf=np.where(tone<=.01,0,np.where(tone>=.97,1,kf))
            n1=np.stack([g_(nm[...,c],.9) for c in range(3)],2); n1/=np.linalg.norm(n1,axis=2,keepdims=True)+1e-6; d_=max(2,int(round(3*u_))); c1=np.maximum(1-(n1*np.roll(n1,-d_,0)).sum(2),1-(n1*np.roll(n1,-d_,1)).sum(2)); cl_=line(c1>p.get('fcr',.10),1.4,.24)&fm
            K=np.where(fm,np.maximum(kf,(I&~(wl>0))|cl_),K); ed=fm&(cv2.erode((fm|own('Eye','eyebrows','eyelashes')).astype(np.uint8),np.ones((3,3)))==0); K=np.where(ed,1,K)
            K=np.where(own('eyebrows','eyelashes'),1,K); ey_=own('Eye'); wr=(cv2.dilate(ey_.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(max(3,int(round(p.get('few',7)*u_))|1),)*2))>0)&(fm|own('eyelashes')); K=np.where(wr,0,K); K=np.where(ey_,np.where(g_(A,.3)<p.get('feye',.06),1,0),K)
            if p.get('fhair') is not None: ha=own('hair'); hs=A/np.maximum(g_(A*ha,14.)/np.maximum(g_(ha,14.),1e-3),1e-3); K=np.where(ha,np.where(g_(hs,.7)>p['fhair'],0,1),K)
            red=np.where(fm|own('Eye'),0,red); K=K.astype(np.float32)
    if N9:      # red is him, his bullet, the noisy man's things, fire, and the red ink on the chart, the price board and the dial
        ra=cv2.GaussianBlur((alb[...,0]-alb[...,1]).astype(np.float32),(0,0),max(.6,1.2*SC)); shirt=M('outfit_male_casualsuit04'); rd=M('DrumRed','MegaR','ConeCap','SawOrange','Brass','Lead','RipeBrass','RipeLead','FireSkin','FireBall','PanelRed','TagInk')|(shirt&(ra>.42))|(print9&(ra>.22)); red=np.where(rd,1,red); K=np.where(rd,np.where((I|(V<q[0]*.30))&~M('FireSkin','FireBall','PanelRed','TagInk')&~print9,1,0),K)
        sh_=shirt&(cv2.GaussianBlur(alb[...,0].astype(np.float32),(0,0),max(.6,1.2*SC))>.75); red=np.where(sh_|M('BagInk','FireCore'),0,red); K=np.where(M('BagInk','FireCore')|sh_,0,K)
        bc=M('chart')&(cv2.GaussianBlur((alb[...,2]-alb[...,0]).astype(np.float32),(0,0),max(.6,1.2*SC))>.18); blue|=bc; red=np.where(bc,1,red); K=np.where(bc,0,K)      # the price of spaghetti is blue: two red lines on one chart are one line
        if p.get('burn') and sky.any():      # the glow of a city on fire
            y=np.mgrid[0:H,0:W][0]; hz=np.percentile(y[sky],97); g=np.clip(1-(hz-y)/(p['burn']*H),0,1)**1.4*.9; dots=screen(H,W,g.astype(np.float32),p.get('pitch',7)*2); red=np.where(sky,dots,red); K=np.where(sky,1-dots,K)
    if BOOK in('3','4','5','6','7','9','10','12','fp','fb'):      # sauce on the noodles of his hands
        g=cv2.GaussianBlur(alb[...,1]/np.maximum(alb[...,0],1e-3),(0,0),1.2); sa=pasta&(g<.33)&~M('Beam'); red=np.where(sa,1,red)
    if BOOK in('14','15','29','30'):      # a frog's eye: white, a ring, and a black pupil lying down
        e=M('FrogEye'); K=np.where(e&(cv2.medianBlur((A*4000).clip(0,255).astype(np.uint8),5)<np.where(M('FrogEye_small'),44,170)),1,np.where(e&~I,0,K)); K=np.where(e&(Gz>1.2),0,K); K=np.where(M('BlindEye')&~I,0,K)      # Dart's blind eye has no pupil
    if BOOK=='14' and M('permit').any(): pm=M('permit'); q_=lambda a:cv2.GaussianBlur(a.astype(np.float32),(0,0),.8); rr=pm&(q_(alb[...,0]-alb[...,2])>.22)&(q_(alb[...,2])<.4); K=np.where(pm,(q_(A)<.30)&~rr,K); red=np.where(pm,rr,red)      # printed paper, as it is
    if BOOK=='14': rd=M('RedBrass','RedLead','ChipRed'); red=np.where(rd,np.where(hi|((Gz>.9)&rd),0,1),red); K=np.where(rd,np.where(I|((V<q[0]*.12)),1,0),K)      # his bullets, wherever they are
    cl=cl|(M('Card')&~M('CardEdge')&(BOOK in('2','14')))
    if BOOK=='14' and M('ScarInk').any(): sc=M('ScarInk'); e_=max(5,int(22*SC)|1); rg_=(cv2.dilate(sc.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(e_,e_)))>0)&~sc&M('Frog_'); K=np.where(sc,1,np.where(rg_,0,K))      # Dart's scar: a black cut with a white edge
    if cl.any(): ra=cv2.GaussianBlur((alb[...,0]-alb[...,1]).astype(np.float32),(0,0),2); red=np.where(cl,np.where(ra>.27,1,np.where(ra>.12,screen(H,W,np.full((H,W),.42,np.float32),p.get('pitch',9)*2,75),0)),red); K=np.where(cl,np.where(M('Cloth'),V<.12,(A<.12)&(ra<.12)|I),K)
    if BL:      # Melikoi is the only blue thing in the book
        bl=lambda q,s:cv2.GaussianBlur(q.astype(np.float32),(0,0),max(.6,s*SC)); blue=M('ShrimpShellB','CardBlue','BeamCore'); red=np.where(M('CardBlue','BeamCore'),1,red); K=np.where(M('BeamCore'),0,K)
        pi_=np.isin(mi,[i for i,n in enumerate(names) if n.startswith('Pic') and not n.startswith('PicFrame')])      # the portraits of Shrimp
        if pi_.any(): A1=bl(A,1.6); ra=bl(alb[...,0]-alb[...,2],1.6); sk=pi_&(ra>.20); pk=screen(H,W,np.where(A1<.035,1.,np.where(A1<.11,.46,0.)).astype(np.float32),p.get('pitch',7)*2); red=np.where(pi_,np.where(sk,screen(H,W,np.where(A1>.42,.2,p.get('pic',.62)).astype(np.float32),p.get('pitch',7)*2,75),0),red); K=np.where(pi_,np.where(sk,(A1<.10)*1.,pk),K)
        red=np.where(M('TagRed'),1,red); K=np.where(M('TagRed','CardBlue'),0,K); K=np.where(M('TagInk','CardInk'),1,K)
        ln=M('ShadeLens'); K=np.where(ln|M('ShadeFrame'),np.where(ln&(Gz>.30),0,1),K); red=np.where(ln|M('ShadeFrame'),0,red)
        if D2 and ln.any(): gl=(ln|M('ShadeFrame')).astype(np.uint8); r=(cv2.dilate(gl,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(max(5,int(17*SC)|1),)*2))>0)&(gl==0); K=np.where(r,0,K); red=np.where(r,0,red)      # a white edge, or black glasses vanish under a black brim
        hot=M('BeadEyeB')&(E>.25); K=np.where(hot,np.where(I,1,0),K); red=np.where(hot,0,red)
    if BOOK=='fp':
        rd=M('LunchRed','InkR','BannerInk','Bowl','outfit_male_casualsuit','KidBow','Rim','Beak'); red=np.where(rd,1,red); K=np.where(rd,np.where(I|(V<q[0]*.5),1,0),K)
        pi_=np.isin(mi,[i for i,n in enumerate(names) if n=='Pic' or n.startswith('Pic.')])      # the school photo is the page's own flash panel, printed as it is
        if pi_.any(): K=np.where(pi_,(alb.max(2)<.25)*1.,K); rp=pi_&(alb[...,0]-alb[...,2]>.25); bp=pi_&(alb[...,2]-alb[...,0]>.25); blue|=bp; red=np.where(pi_,(bp|rp)*1.,red)
    if SC==1 and BOOK in('13','15','18','19','20','21','22','23','24','25','26','27','28','29','30'):      # Mr. Finley's neck is black. In the small roughs the lines between his scales run together there; at print size they do not
        fh=M('fishskin','fin_skin')
        if fh.any():
            s_=12*max(1.,W/3600); g_=lambda q:cv2.GaussianBlur(q.astype(np.float32),(0,0),s_); de=g_(K*fh)/np.maximum(g_(fh),1e-3); nk=(fh&(de>.47)).astype(np.uint8); nk=cv2.morphologyEx(nk,cv2.MORPH_OPEN,np.ones((25,25))); k_=fh&(cv2.dilate(nk,np.ones((15,15)))>0); K=np.where(k_,1,K); red=np.where(k_,0,red)
    if p.get('rim'):      # a white edge round these people, so that black uniforms stand out from a dark band
        fo=set(J.get('rim',[])); pm=np.isin(oi,[i for i,n in enumerate(on) if n in fo]).astype(np.uint8); e=max(5,int(26*SC)|1); r=(cv2.dilate(pm,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(e,e)))>0)&(pm==0)&(dep>.05); K=np.where(r,0,K); red=np.where(r,0,red)
    if (N9 or BOOK in('17','18','19','20','21','22','23','24','25','26','27','28','29','30')) and not p.get('ground') and not p.get('solid'):      # a white edge round every person and what he holds, against anything that stands more than a hand behind him, another person too
        fo=set(J.get('fg',[])); pm=np.isin(oi,[i for i,n in enumerate(on) if n in fo or n.startswith(p.get('edge',()))])&~thin; e=max(3,int(p.get('ew',17)*SC)|1); far=np.where(sky|(dep<=0),1e3,dep); nd=cv2.erode(np.where(pm,far,1e4).astype(np.float32),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(e,e))); r=(nd<9e3)&(far-nd>.12+.05*nd)&~thin&~shell; K=np.where(r,0,K); red=np.where(r,0,red); blue&=~r
    if p.get('outl'): n=p['outl']; pm=(pasta*1).astype(np.uint8); r=(cv2.dilate(pm,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*n+1,2*n+1)))>0)&~cv2.morphologyEx(pm,cv2.MORPH_CLOSE,np.ones((9,9))).astype(bool); K=np.where(r,1,K)
    if p.get('noblue'): red=np.where(blue,0,red); K=np.where(blue,np.maximum(K,screen(H,W,np.full((H,W),.46,np.float32),p.get('pitch',7)*2)),K); blue[:]=False      # the same memory, seen by somebody who sees no colour
    if p.get('nored'): K=np.where(red>.5,np.maximum(K,screen(H,W,np.full((H,W),.34,np.float32),p.get('pitch',7)*2)),K); red[:]=0
    out=np.ones((H,W,3),np.float32); R=np.where(blue[...,None],np.array(BLUE,np.float32)/255,np.array(RED,np.float32)/255); out=out*(1-red[...,None])+R*red[...,None]; out*=1-K[...,None]*.96
    im=(out*255).astype(np.uint8); im=im if PRINT and SC==1 else cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA); 
    if p.get('cut'): m=((dep<p['cut'])&~tex&~M('metal','office_note','Green','vintage','DarkWood','Wains')).astype(np.uint8)*255; m=cv2.dilate(m,np.ones((5,5))); nc,lb,st,_=cv2.connectedComponentsWithStats(m); m=np.where(lb==1+int(st[1:,4].argmax()),255,0).astype(np.uint8); cv2.imwrite(D+pid+'_a.png',cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA))
    elif p.get('ground') or p.get('pop'): fo=set(J.get('fg',[])); m=np.isin(oi,[i for i,n in enumerate(on) if n in fo]).astype(np.uint8)*255; m=cv2.dilate(m,np.ones((5,5))); cv2.imwrite(D+pid+'_a.png',cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA))
    elif p.get('solid'): m=((oi>0)*255).astype(np.uint8); cv2.imwrite(D+pid+'_a.png',cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA))
    elif p.get('bang'): m=(M('ShrimpShell','Frog','Drum','Collar','Shades','Tongue','Steel','Card','Trench','outfit','Felt','HatBand','BeadEye','Pasta','Sauce','Skin','shoes','Nickel','Grip','GunDark','Bore','Belt')*255).astype(np.uint8); cv2.imwrite(D+pid+'_a.png',cv2.resize(cv2.dilate(m,np.ones((9,9))),(w,h),interpolation=cv2.INTER_AREA))
    if save: cv2.imwrite(D+pid+'.png',im[...,::-1],[cv2.IMWRITE_PNG_COMPRESSION,1])
    if save and p.get('flip') and BOOK in('12','14'):      # the picture turned round, so that he stays on his side; comic.py has turned the places for the lettering
        for q_ in(D+pid+'.png',D+pid+'_a.png'):
            if os.path.exists(q_): cv2.imwrite(q_,cv2.imread(q_,-1)[:,::-1],[cv2.IMWRITE_PNG_COMPRESSION,1])
    return im
RED=(226,52,38)
if __name__=='__main__':
    for a in sys.argv[1:]: ink(a); print(a)
