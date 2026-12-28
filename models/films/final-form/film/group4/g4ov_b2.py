_f=lambda s,b=True:ImageFont.truetype(LB if b else LB.replace('-Bold','-Regular'),s)
def _end(im,t):
    k=im.width/1280;d=ImageDraw.Draw(im,'RGBA');tx='Boogers, '*40;f=_f(int(17*k),False)
    d.rectangle((0,int(604*k),im.width,im.height),fill=(0,0,0,150))
    for i in range(5):d.text((int((24-i*31)*k),int((612+i*20.5)*k)),tx,font=f,fill=(235,235,230,255))
    return im
OV['end']=_end
