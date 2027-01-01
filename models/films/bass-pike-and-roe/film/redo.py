# redo.py frame... : renders single pictures of the film again, over the old ones
import sys,os; REDO=[int(x) for x in sys.argv[1:]]; sys.argv=['bps.py','x']; exec(open('~/w/bps.py').read()); setup(1280,720,4,1)
for f in REDO: draw(f,'~/w/stR.exr'); os.replace('~/w/stR.json',f'~/w/ex/{f:05d}.json'); os.replace('~/w/stR.exr',f'~/w/ex/{f:05d}.exr')
