"""strip.py OUT SHOTS... : 7 pictures across, at every 1/4 s"""
import glob,sys,os; D=os.environ.get('D','../t/prev/draft'); K=int(os.environ.get('K',2)); from PIL import Image,ImageDraw
F=[f for a in sys.argv[2:] for f in sorted(glob.glob(f'{D}/{a}/0*.png'))[::K]]; n=7; o=Image.new('RGB',(n*274,-(-len(F)//n)*154))
for i,f in enumerate(F): im=Image.open(f).convert('RGB').resize((274,154)); ImageDraw.Draw(im).text((4,2),f.split('/')[-2]+' '+f[-8:-4],fill='white'); o.paste(im,(i%n*274,i//n*154))
o.save(sys.argv[1])
