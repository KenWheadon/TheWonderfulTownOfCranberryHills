import sys,glob; from PIL import Image
fs=sys.argv[2:]; C=2; W,H=768,432; im=Image.new('RGB',(C*W,(len(fs)+C-1)//C*H))
for i,f in enumerate(fs): im.paste(Image.open(f).convert('RGB').resize((W,H)),(i%C*W,i//C*H))
im.save(sys.argv[1],quality=88)
