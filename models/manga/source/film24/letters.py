"""FAMILY STYLE, chapter 24: every word, sound and drawn line, panel by panel. The tools are those of the chapters before. s Shrimp Detective, x Melikoi, w Salandra"""
import math,random,numpy as np
from letters23b import *
def MEL(at,t,size=56,**k): return SAY(at,t,'x',size,**k)
def PHOTO(a=.075,b=.055,full=0):
    """a photograph in a black album: a white edge, and a corner on each corner"""
    def f(C,w,h,PT):
        x0,y0,x1,y1=(w*.11,h*.19,w*.89,h*.90) if full else (w*a,h*b,w*(1-a),h*(1-b)); q=34; D=C.d; k=C.k; R_=lambda u,v,s,t,c:D.rectangle([u*k,v*k,s*k,t*k],fill=c)
        for c,o in((K,None),):
            R_(-9,-9,w+9,y0,c); R_(-9,y1,w+9,h+9,c); R_(-9,-9,x0,h+9,c); R_(x1,-9,w+9,h+9,c)
        for u,v,s,t in((x0,y0,x1,y0+q),(x0,y1-q,x1,y1),(x0,y0,x0+q,y1),(x1-q,y0,x1,y1)): R_(u,v,s,t,Wh)
        z=95
        for X,Y,sx,sy in((x0,y0,1,1),(x1,y0,-1,1),(x0,y1,1,-1),(x1,y1,-1,-1)): D.polygon([((X-sx*12)*k,(Y-sy*12)*k),((X+sx*z)*k,(Y-sy*12)*k),((X-sx*12)*k,(Y+sy*z)*k)],fill=(120,120,120),outline=Wh)
    return('fn',f)
L={
'0a':[],
'1a':cap2((.085,.06),'THE SIGN SAID HE WAS A DETECTIVE.','IT SAID "ALSO".'),
'2a':[MEL((.27,.14),'DID YOU COME\nTO ARREST ME?'),SAY((.80,.17),'NO.','s',60)],
'2b':[MEL((.27,.20),'OH.',68)],
'3a':cap2((.085,.06),'IT LOOKED LIKE MY OFFICE.','THERE WAS MORE OF ME IN IT.'),
'4a':[MEL((.27,.14),'SIT DOWN.\nPLEASE.')],
'4b':[SAY((.74,.14),'NICE COUCH.','s',58),MEL((.24,.17),'THANK YOU.',56)],
'5a':[cap((.085,.06),"I'D NEVER THOUGHT ABOUT",size=70),cap((.085,.125),'WHERE I CAME FROM.',size=70),MEL((.27,.30),'ME NEITHER.',64)],
'6a':[SAY((.73,.18),'THAT WAS\nNARRATION.','s',60)],
'6b':[MEL((.27,.18),'I KNOW.',64)],
'7a':[cap((.06,.08),'I DECIDED TO THINK QUIETER.',size=60)],
'7b':[MEL((.27,.18),'I CAN STILL\nHEAR YOU.',60)],
'8a':[SAY((.73,.13),'THERE WAS A FORM.\nI LEFT IT BLANK.','s',52)],
'8b':[],
'8c':[MEL((.27,.20),'I HAVE\nAN ALBUM.',60)],
'9a':[PHOTO(full=1),MEL((.34,.115),"THAT'S MY MOM.",66)],
'10a':[SAY((.72,.13),'SHE HAS YOUR EYES.','s',56)],
'10b':[MEL((.27,.17),'WE WENT THROUGH\nA LOT OF TOASTERS.',54)],
'11a':[PHOTO(),MEL((.27,.14),"THAT'S MY DAD.",56)],
'11b':[SAY((.73,.20),"HE'S NOT\nIN IT.",'s',58)],
'11c':[MEL((.27,.20),"NO. HE'S A SHRIMP,\nTHOUGH.",52)],
'12a':[PHOTO(),MEL((.24,.24),'MY UNCLE.',54)],
'12b':[PHOTO(),MEL((.22,.18),'MY AUNTS.',54)],
'12c':[PHOTO(),MEL((.36,.19),'MY COUSINS, AT THE LAKE.',48)],
'13a':[SAY((.27,.18),'NOTICE ANYTHING?','s',58)],
'13b':[MEL((.27,.14),'HE GREW\nA MUSTACHE.',58)],
'14a':[SAY((.72,.20),'I BROUGHT MINE.','s',58)],
'14b':[],
'15a':[PHOTO(full=1),SAY((.64,.115),"THAT'S MY GRANDMOTHER.",'s',62)],
'16a':[MEL((.27,.18),"SHE'S TALL.",62)],
'16b':[SAY((.73,.18),'I ALWAYS LOOKED\nUP TO HER.','s',56)],
'17a':[PHOTO(),MEL((.27,.15),"THERE'S ONE.",56)],
'17b':[SAY((.73,.16),'SHE MARRIED IN.','s',58)],
'18a':[PHOTO(),SAY((.72,.14),"THAT'S MY DAD.",'s',56)],
'18b':[MEL((.27,.20),"HE'S NOT\nIN IT.",58)],
'18c':[SAY((.73,.20),"NO. HE'S A\nSHRIMP, TOO.",'s',54)],
'19a':[SAY((.27,.20),"SOMEBODY HERE\nDOESN'T FIT.",'s',56)],
'19b':[MEL((.27,.20),'WHO?',66)],
'19c':[SAY((.73,.20),'ME.','s',70)],
'20a':cap2((.085,.06),'TWO DETECTIVES.','ONE CASE.'),
'21a':[MEL((.27,.18),'WHAT DO\nWE HAVE?',60)],
'21b':[SAY((.73,.18),'STRING.','s',64)],
'22a':[SAY((.70,.12),'WHAT DO WE HAVE\nIN COMMON?','s',52)],
'22b':[MEL((.27,.21),'THE HAT. THE COAT.\nTHE VOICE.',52)],
'22c':[SAY((.73,.20),'BEFORE THAT.','s',58)],
'23a':[MEL((.27,.19),'I LOOK AT THINGS.',58)],
'23b':[MEL((.50,.11),'FOR TOO LONG.',56)],
'24a':[fx((.60,.14),'FZZZZT!',330,rot=-6)],
'25a':[fx((.45,.13),'BANG!',430,rot=-6),hit(130)],
'26a':[fx((.76,.22),'SHLORP',170,rot=-5)],
'26b':[fx((.24,.22),'SHLORP',170,rot=5)],
'27a':[],'27b':[],
'27c':[SAY((.66,.13),'SAME RECIPE.','s',58)],
'28a':cap2((.085,.06),'WHERE DO SPAGHETTI SHRIMP','COME FROM?'),
'29a':[MEL((.27,.20),'I WAS BORN\nWITH IT.',58)],
'29b':[MEL((.27,.17),'AND YOU?',58)],
'29c':[SAY((.73,.20),'YARD SALE.\nHALF OFF.','s',58)],
'30a':[SAY((.27,.20),'CASE CLOSED.','s',60)],
'30b':[cap((.06,.08),"IT DIDN'T LOOK CLOSED.",size=58)],
'31a':[],
'31b':[SAY((.66,.12),'THIS IS MY COUCH.','s',56)],
'32a':[SAY((.72,.18),"THAT'S MY LAMP.",'s',54)],
'32b':[SAY((.30,.14),"THAT'S MY RUG.",'s',54)],
'32c':[SAY((.76,.17),"THAT'S MY\nCOOKIE JAR.",'s',54)],
'33a':[MEL((.27,.20),'YOU HAVE\nGREAT TASTE.',56)],
'33b':[MEL((.34,.12),'TAKE IT. I ONLY BOUGHT IT\nBECAUSE YOU HAD IT.',48)],
'33c':[MEL((.73,.20),'WHAT ARE YOU\nGOING TO BUY?',54)],
'34a':[cap((.085,.90),'FAMILY HELPS YOU MOVE.',size=72)],
'35a':cap2((.085,.06),'IT WAS ALL BACK.','IT WAS AS UGLY AS EVER.'),
'36a':[SAY((.25,.15),'I NEVER LIKED\nTHAT COUCH.','w',56)],
'36b':[SAY((.73,.17),'ME NEITHER.','s',58)],
'36c':[SAY((.25,.15),'DID YOU FIND OUT WHERE\nYOU COME FROM?','w',44),SAY((.76,.16),'I FOUND OUT WHERE\nTHE COUCH WENT.','s',44)],
'37a':[cap((.06,.08),"I'D READ THE TAG A HUNDRED TIMES.",size=54)],
'37b':[],
'37c':[cap((.06,.10),"I'D NEVER TURNED IT OVER.",size=54)],
'38a':[SAY((.27,.14),'WHOSE YARD\nWAS IT?','w',62)],
'38b':[],
'39a':cap2((.085,.06),'WHOSE HOUSE','DID I BUY IT FROM?'),
}
from trim import at as AT
def cover(C): C.sfx(AT(1000,290),'FAMILY',420,rot=-3,fill=Wh,edge=K,halo=R,seed=9,jit=.07); C.sfx(AT(1000,620),'STYLE',420,rot=-3,fill=Wh,edge=K,halo=R,seed=4,jit=.07); C.text(AT(1000,870),'A SHRIMP DETECTIVE MYSTERY','talk',74,Wh,stroke=12,sfill=K); C.caption(AT(90,2620),'CHAPTER 24',size=74,dark=True)
FX={'00':[cover]}
