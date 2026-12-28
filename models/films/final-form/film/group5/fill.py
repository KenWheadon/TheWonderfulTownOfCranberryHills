# fill.py script scene : render the frames that need.py listed
import sys;SC,SN=sys.argv[1:3];sys.argv=['x','x'];exec(open(SC).read());setup(1280,720,2,4)
import os,glob,json
for f in sorted(sum((json.load(open(p)) for p in glob.glob(f'~/w/{SN}/need_*.json')),[])):
    p=f'~/w/{SN}/ex/{f:05d}'
    if not os.path.exists(p+'.exr'):draw(f,f'/tmp/fill_{SN}.exr');os.replace(f'/tmp/fill_{SN}.json',p+'.json');os.replace(f'/tmp/fill_{SN}.exr',p+'.exr')
print('FILLED');os._exit(0)
