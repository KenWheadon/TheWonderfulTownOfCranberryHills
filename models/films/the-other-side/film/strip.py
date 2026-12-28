import sys;A_=sys.argv[1:];sys.argv=['film.py','x']
exec(open('~/w/film.py').read().split("if __name__=='__main__'")[0])
setup(320,180,2,2);bpy.context.scene.render.use_motion_blur=False
from PIL import Image as I2
fs=[]
for q in A_:
    n,a,b,st=q.split(':');s=[x for x in ED if x[0]==n][0]
    for f in range(int(float(a)*24),int(float(b)*24),int(st)):draw(s[1]+f,f'~/w/st/{n}{f:03d}.jpg');fs.append(f'~/w/st/{n}{f:03d}.jpg')
open('~/w/st/list','w').write('\n'.join(fs))
