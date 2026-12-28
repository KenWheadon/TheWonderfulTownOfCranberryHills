# batch.py part parts seconds : renders still-missing frames, then exits when the time is up
import sys,time,os;T0=time.time();part,parts,lim=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3])
src=open('~/w/film.py').read().split("if __name__=='__main__'")[0];exec(compile(src,'film.py','exec'))
setup(1280,720,4,1);todo=[]
for n,a,k,_ in ED:
    d='fr2' if n=='cool' else 'fr';todo+=[(f,f'~/w/{d}/{f:05d}.jpg') for f in range(a,a+k) if not os.path.exists(f'~/w/{d}/{f:05d}.jpg')]
L=len(todo);todo=todo[L*part//parts:L*(part+1)//parts];last=30
for f,o in todo:
    if time.time()-T0+last*1.15>lim:break
    t=time.time();draw(f,o[:-4]+'_tmp.jpg');os.rename(o[:-4]+'_tmp.jpg',o);last=time.time()-t
