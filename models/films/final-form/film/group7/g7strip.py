"""the two-inch strip of Form 9 with Box 1, and Finley's answer written with the burnt end of a cigarette"""
SW_,SH_=.210,.052
def strip_tex(fn,writ=1,stamp=False,burn=.0):
    W,H=2100,520;im=Image.new('RGB',(W,H),(238,235,226));d=ImageDraw.Draw(im);d.rectangle((60,60,2040,400),outline=(40,40,44),width=7);d.text((95,80),'BOX 1',font=font(44),fill=(40,40,44));d.text((300,72),'What are you?',font=font(62),fill=(30,30,34))
    if writ:
        fs=[f for f in glob.glob('/usr/share/fonts/**/*.[to]tf',recursive=True) if any(k in f for k in('Oblique','Italic')) and 'Mono' not in f];ft=ImageFont.truetype(sorted(fs)[0],150) if fs else font(150)
        L=Image.new('L',(W,H),0);dl=ImageDraw.Draw(L);x=330;r=random.Random(3)
        for c in 'Still Mr. Finley'[:max(1,int(16*writ))]:
            g=Image.new('L',(220,300),0);ImageDraw.Draw(g).text((40,60),c,font=ft,fill=255,stroke_width=5);g=g.rotate(r.uniform(-7,7),resample=Image.BICUBIC);L.paste(255,(int(x)-40,115+r.randint(-9,9)),g);x+=dl.textlength(c,font=ft)*1.06+6
        a=np.asarray(L).astype(float)/255;n=np.random.default_rng(4);g=np.asarray(Image.fromarray((n.random((H//6,W//6))*255).astype(np.uint8)).resize((W,H),Image.BICUBIC))/255.;a=np.clip(a*(.62+.75*g),0,1)[...,None];q=np.asarray(im).astype(float);im=Image.fromarray((q*(1-a)+np.array([26,22,20])*a).astype(np.uint8));d=ImageDraw.Draw(im)
    if stamp:
        S=Image.new('L',(700,330),0);e=ImageDraw.Draw(S);e.rectangle((30,30,670,300),outline=235,width=20);e.text((350,165),'FILED',font=font(180),fill=235,anchor='mm');S=S.rotate(9,expand=True,resample=Image.BICUBIC);b=Image.new('RGB',S.size,(150,20,26));im.paste(b,(1370,70),S)
    # torn, scorched lower edge and a browned corner
    q=np.asarray(im).astype(float);Y,X=np.mgrid[0:H,0:W];n=np.random.default_rng(2);e=np.interp(np.arange(W),np.arange(0,W+60,60),n.uniform(450,505,W//60+1));k=np.clip((Y-(e-55))/55,0,1)[...,None];q=q*(1-k)+np.array([58,34,20])*k;al=(Y<e)*255
    if burn:c=np.hypot(X-W,Y-H*.6)/W+.02*np.sin(Y/9.)+.02*np.sin(X/13.);k=np.clip(1-(c-burn)/.05,0,1)[...,None];q=q*(1-k)+np.array([24,14,10])*k;al=al*(c>burn)
    Image.fromarray(np.dstack([q,al]).clip(0,255).astype(np.uint8)).save(TX+fn)
def strip_obj(name,fn,nx=24,curl=.004):
    m=mat(name,TX+fn,rough=.7,alpha=True);nt=m.node_tree;b=nt.nodes['Principled BSDF'];src=b.inputs['Base Color'].links[0].from_socket;g=nt.nodes.new('ShaderNodeNewGeometry');x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[7].default_value=(.74,.72,.66,1);nt.links.new(g.outputs['Backfacing'],x.inputs[0]);nt.links.new(src,x.inputs[6]);nt.links.new(x.outputs[2],b.inputs['Base Color']);vs=[];uv=[];fs=[]
    for j in(0,1):
        for i in range(nx+1):u=i/nx;vs.append(((u-.5)*SW_,(j-.5)*SH_,curl*math.sin(u*5+1)));uv.append((u,j))
    fs=[(i,i+1,nx+2+i,nx+1+i) for i in range(nx)];return new(name,vs,fs,m,True,uv=[uv[i] for f in fs for i in f])
