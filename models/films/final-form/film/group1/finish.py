"""finish.py c0|titles|b3 : pictures -> clip, line times, sheet, upload"""
import sys,os,json,subprocess as sp,shutil,time;from PIL import Image,ImageDraw,ImageFont,ImageFilter
W=sys.argv[1];C='~/w/share/clips/';F='~/w/';ED=json.load(open(F+'edit.json'));P={'c0':'c_','titles':'t_','b3':'p_'}[W]
S=[(n,a,k) for n,a,k in ED if n[:2]==P and not(W=='c0' and a>=5000)];S.sort(key=lambda q:q[1]);D={n:(a,k) for n,a,k in S}
OF={'c0':[('c0_01','c_door',2.35),('c0_02','c_me',.75),('c0_03','c_made',.6),('c0_04','c_im',.75),('c0_05','c_long',3.7),('c0_06','c_less',.65),('c0_07','c_us',.5),('c0_08','c_read',.75),('c0_09','c_ifi',.6),('c0_10','c_put',.55),('c0_11','c_out',.55),('c0_12','c_just',.8)],'b3':[('b3_01','p_a',.9),('b3_02','p_a',8.75),('b3_03','p_c',1.0)],'titles':[]}[W]
a0=S[0][1];lines=[[l,round((D[n][0]-a0)/24+o,3)] for l,n,o in OF];src=F+'fr/%05d.jpg';n=sum(k for *_,k in S)
if W=='titles':src=F+'tt/%05d.jpg';a0=0;n=480
if W=='b3':
    os.makedirs(F+'pp',exist_ok=True);fo='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';c0=S[2][1];cap=Image.new('RGBA',(1280,720),(0,0,0,0));d=ImageDraw.Draw(cap);d.text((640,646),'PAID FOR BY CURTAINS',font=ImageFont.truetype(fo,34),fill=(244,238,222,255),anchor='mm');sh=Image.new('RGBA',(1280,720),(0,0,0,0));ImageDraw.Draw(sh).text((642,648),'PAID FOR BY CURTAINS',font=ImageFont.truetype(fo,34),fill=(0,0,0,220),anchor='mm');sh=sh.filter(ImageFilter.GaussianBlur(4));cap=Image.alpha_composite(sh,cap);top=Image.new('RGBA',(1280,720),(0,0,0,0));q=Image.new('RGBA',(1280,720),(0,0,0,0));ImageDraw.Draw(q).text((62,658),'A PUBLIC SERVICE ANNOUNCEMENT',font=ImageFont.truetype(fo,24),fill=(0,0,0,220),anchor='lm');q=q.filter(ImageFilter.GaussianBlur(4));ImageDraw.Draw(q).text((60,656),'A PUBLIC SERVICE ANNOUNCEMENT',font=ImageFont.truetype(fo,24),fill=(244,238,222,255),anchor='lm')
    for i in range(n):
        f=a0+i;im=Image.open(src%f).convert('RGB');k=min(1,max(0,(f-c0-4.7*24)/10));l,al=(cap,k) if k>0 else (q,min(1,i/8)*max(0,min(1,(84-i)/10)))
        if al>0:m=l.getchannel('A').point(lambda v:int(v*al));im.paste(l.convert('RGB'),(0,0),m)
        im.save(F+'pp/%05d.jpg'%f,quality=97)
    src=F+'pp/%05d.jpg'
miss=[f for f in range(a0,a0+n) if not os.path.exists(src%f)];assert not miss,(len(miss),miss[:5])
sp.run(['ffmpeg','-y','-v','error','-framerate','24','-start_number',str(a0),'-i',src,'-frames:v',str(n),'-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',F+W+'.mp4'],check=True)
json.dump({'lines':lines},open(F+W+'.json','w'))
if W=='titles':
    import re;src2=open(F+'tcomp.py').read();CA=eval(src2.split('CARDS=')[1].split('\n')[0]);t=0;pk=[]
    for c in CA:pk.append((c[0],t+c[1]-5));t+=c[1]
    pk.append(('title',470))
else:pk=[(n_,a+int(k*.6)) for n_,a,k in S]
c=5 if len(pk)>9 else 3;im=Image.new('RGB',(c*384,-(-len(pk)//c)*216));d=ImageDraw.Draw(im)
for i,(nm,f) in enumerate(pk):p=(i%c*384,i//c*216);im.paste(Image.open(src%f).resize((384,216)),p);d.text((p[0]+5,p[1]+3),nm,fill=(255,255,0))
im.save(F+W+'.jpg',quality=88)
sp.run([sys.executable,F+'sfx.py',W],check=True)
for e in('.mp4','.json','_sfx.wav','.jpg'):shutil.copyfile(F+W+e,C+'.tmp_'+W+e);os.replace(C+'.tmp_'+W+e,C+W+e)
print(W,n/24,lines);print(sp.run(['ffprobe','-v','error','-count_frames','-show_entries','stream=codec_name,width,height,pix_fmt,nb_read_frames,duration','-of','csv=p=0',C+W+'.mp4'],capture_output=True,text=True).stdout)
