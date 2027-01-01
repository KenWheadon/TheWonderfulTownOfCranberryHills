import glob,sys; from PIL import Image,ImageDraw
F=[f for a in sys.argv[2:] for f in sorted(glob.glob(f'../out/board/{a}/*.png'))]; n=4; o=Image.new('RGB',(n*384,-(-len(F)//n)*216))
for i,f in enumerate(F): im=Image.open(f).convert('RGB').resize((384,216)); ImageDraw.Draw(im).text((5,3),f.split('/')[-2]+' '+f[-8:-4],fill='white'); o.paste(im,(i%n*384,i//n*216))
o.save(sys.argv[1])
