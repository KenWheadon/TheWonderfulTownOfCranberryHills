# batch.py worker claimdir : claims 6-frame chunks and renders the missing ones
import sys,time,os;QW,CD=sys.argv[1:3];sys.argv=['cv.py','x'];exec(open('~/w/cv.py').read());setup(1152,648,2,2)
os.makedirs(CD,exist_ok=True)
for n,a,k,_ in sorted(ED,key=lambda e:(os.environ.get('FIRST','').split(',')+[e[0]]).index(e[0])):
    for c in range(a,a+k,6):
        todo=[f for f in range(c,min(c+6,a+k)) if not os.path.exists(f'~/w/ex/{f:05d}.exr')]
        if not todo:continue
        try:os.mkdir(f'{CD}/{c}')
        except FileExistsError:continue
        for f in todo:o=f'~/w/st{QW}.exr';draw(f,o);os.replace(o[:-4]+'.json',f'~/w/ex/{f:05d}.json');os.replace(o,f'~/w/ex/{f:05d}.exr')
