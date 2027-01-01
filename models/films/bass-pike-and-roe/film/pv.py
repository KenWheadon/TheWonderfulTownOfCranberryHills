# pv.py OUT frames... : contact sheet of finished pictures, with the words
import sys,json; from PIL import Image; import story
ED=json.load(open('edit.json')); F=[int(x) for x in sys.argv[2:]]; im=Image.new('RGB',(1920,-(-len(F)//3)*360))
for i,f in enumerate(F): n,a,k=next(e for e in ED if e[1]<=f<e[1]+e[2]); im.paste(story.words(Image.open(f'fr/{f:05d}.jpg').convert('RGB'),n,(f-a)/24).convert('RGB').resize((640,360)),(i%3*640,i//3*360))
im.save(sys.argv[1])
