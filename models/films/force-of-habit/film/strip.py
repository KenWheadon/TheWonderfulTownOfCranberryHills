import sys,os;from PIL import Image
a,b,n=map(int,sys.argv[1:4]);c=4;fs=[a+round(i*(b-a)/(n-1)) for i in range(n)];S=Image.new('RGB',(c*480,-(-n//c)*270))
for i,f in enumerate(fs):
    p=f'~/w/fr/{f:05d}.jpg'
    if os.path.exists(p):S.paste(Image.open(p).resize((480,270)),(i%c*480,i//c*270))
S.save('/tmp/strip.jpg',quality=88)
