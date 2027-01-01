"""score.py : Living Records, note by note. 13 pictures a beat (about 111 beats a minute), swung: the second half of a beat comes at two thirds.
D minor for the shelves, F major for the jingle, G major for the chorus that is only sung once. Beat 0 is the first beat of the band."""
import os
FILM=os.environ.get("FILM","")                  # the folder of the film, when this is its sound
FPS=24; BT=13/FPS; PRE=3.25 if FILM else 3.2; at=lambda b:b*BT; T=2/3
R1=[(0,.62),(T,.32),(1,1.6),(2+T,.32),(3,.62),(3+T,.32),(4,2.3)]          # Pick a re-cord off the shelf
R2=[(0,.62),(T,.32),(1,.95),(2,1.3),(4,.62),(4+T,.32),(5,1.9)]            # That's the last time. Breathe it in
R3=[(0,.9),(1,.9),(2,.62),(2+T,.62),(4,2.6)]                             # Please don't come on down
LIV='liv/lˈɪv ing/ɪŋ rec/ɹˈɛk ords/ɚdz'; RL=[(0,.62),(T,.32),(1,.95),(2,1.1)]            # Living Records!
def line(b,text,syl,tune,r=R1,**k): return (text,[(b+q,d,*s.split('/'),m) for (q,d),s,m in zip(r,syl.split(),tune,strict=True)],k)
# ---- Vice Principal Void
V1a='pick/pˈɪk a/ə re/ɹˈɛk cord/ɚd off/ˈɔf the/ðə shelf/ʃˈɛlf'; A=(62,64,65,65,64,62,57); B=(62,62,67,65,62,60,58); C=(61,62,64,64,65,67,69); D=(69,67,65,62,64,61,62)
def verse(b,L): return [line(b+8*i,q[0],q[1],n,q[2] if len(q)>2 else R1) for i,(q,n) in enumerate(zip(L,(A,B,C,D)))]
PLEASE='please/plˈiz dont/dˈoʊnt come/kˈʌm on/ˈɑn down/dˈaʊn'
VOID=verse(16,[('Pick a record off the shelf.',V1a),('It will sing to you itself.','it/ɪt will/wɪl sing/sˈɪŋ to/tə you/jˈu it/ɪt self/sˈɛlf'),
  ('Hold it close, and hear it spin.','hold/hˈoʊld it/ɪt close/klˈoʊs and/ænd hear/hˈɪɹ it/ɪt spin/spˈɪn'),
  ("That's the last time. Breathe it in.",'thats/ðˈæts the/ðə last/lˈæst time/tˈaɪm breathe/bɹˈið it/ɪt in/ˈɪn',R2)])+[
 line(52,'Living Records!',LIV,(65,65,67,65),RL),line(68,'Living Records!',LIV,(65,65,69,65),RL),
 line(56,"Every song's a last goodbye.",'ev/ˈɛv ry/ɹi songs/sˈɔŋz a/ə last/lˈæst good/ɡʊd bye/bˈaɪ',(62,62,65,65,67,65,62)),
 line(72,'Hear it once,','hear/hˈɪɹ it/ɪt once/wˈʌns',(64,64,67),[*R1[:2],(1,1.1)]),line(72,'and let it die.','and/ænd let/lˈɛt it/ɪt die/dˈaɪ',(67,69,67,64),R1[3:]),
 line(80,"Please don't come on down!",PLEASE,(70,69,67,65,67),R3),line(88,"Please don't come on down!",PLEASE,(69,67,64,67,65),R3)]+verse(104,[
  ('All our songs are classics here.','all/ˈɔl our/ɑɹ songs/sˈɔŋz are/ɑɹ clas/klˈæ sics/sɪks here/hˈɪɹ'),("So they say. It isn't clear.",'so/sˈoʊ they/ðeɪ say/sˈeɪ it/ɪt is/ˈɪz nt/ənt clear/klˈɪɹ'),
  ('No one living can recall','no/nˈoʊ one/wʌn liv/lˈɪv ing/ɪŋ can/kæn re/ɹɪ call/kˈɔl'),('even one song. None at all.','e/ˈiv ven/ən one/wˈʌn song/sˈɔŋ none/nˈʌn at/æt all/ˈɔl',R2)])+[
 line(156,'I had one I loved the best.','i/aɪ had/hæd one/wˈʌn i/aɪ loved/lˈʌvd the/ðə best/bˈɛst',(62,62,65,65,67,65,62),soft=1),
 line(164,'Played it once, like all the rest.','played/plˈeɪd it/ɪt once/wˈʌns like/laɪk all/ˈɔl the/ðə rest/ɹˈɛst',(62,62,67,65,65,64,62),soft=1),
 line(172,"Now I'll sing you all I know:",'now/nˈaʊ ill/aɪl sing/sˈɪŋ you/ju all/ˈɔl i/aɪ know/nˈoʊ',(62,62,65,65,67,69,67),soft=1),
 line(192,'Here\'s a new one. Hold on tight.','heres/hˈɪɹz a/ə new/nˈu one/wʌn hold/hˈoʊld on/ˈɑn tight/tˈaɪt',(67,67,71,69,67,64,67)),
 line(200,'It will not be here tonight.','it/ɪt will/wɪl not/nˈɑt be/bi here/hˈɪɹ to/tə night/nˈaɪt',(64,64,67,67,69,67,66)),
 line(208,'Living Records, turn around!','liv/lˈɪv ing/ɪŋ rec/ɹˈɛk ords/ɚdz turn/tˈɜɹn a/ə round/ɹˈaʊnd',(67,67,71,69,71,69,67)),
 line(216,"Please, oh please, don't come on down!",'please/plˈiz oh/oʊ please/plˈiz dont/dˈoʊnt come/kˈʌm on/ˈɑn down/dˈaʊn',(72,72,71,69,66,69,67)),
 line(224,"Once you've heard it, it is gone.",'once/wˈʌns youve/juv heard/hˈɜɹd it/ɪt it/ɪt is/ɪz gone/ɡˈɔn',(71,71,71,69,67,64,64)),
 line(232,'So we do not sing a...','so/sˈoʊ we/wi do/dˈu not/nˈɑt sing/sˈɪŋ a/ə',(66,66,69,69,72,72),R1[:5]+[(3+T,1.2)])]
CUT=237                                  # the needle comes off in the middle of "along"
# ---- the records themselves: four voices who live in the sleeves
def jingle(b,ch): return [line(b,'Living Records!',LIV,n,RL) for n in [ch]]
def records():
    F1=dict(s=(69,69,72,69),a=(65,65,69,65),t=(60,60,65,60),b=(53,53,48,53)); F2=dict(s=(72,72,74,72),a=(69,69,70,69),t=(65,65,65,65),b=(53,53,46,53))
    down=dict(s=(74,74,72,72,69),a=(69,69,67,70,65),t=(65,65,64,64,60),b=(53,53,48,48,41)); G1=dict(s=(71,71,74,71),a=(67,67,71,67),t=(62,62,67,62),b=(55,55,50,52))
    oo=dict(s=((74,70),(69,69)),a=((70,67),(67,64)),t=((65,62),(61,61)),b=((46,43),(45,45)))
    tg=dict(s=(76,76,76,74,74,72,74),a=(67,67,72,69,69,66,71),t=(64,64,67,66,62,62,67),b=(48,48,48,50,50,50,43))
    P={}
    for w in 'satb':
        L=[]
        for b,c in((48,F1),(52,F2),(64,F1),(68,F2)): L+=jingle(b,c[w])
        L+=[line(88,"Please don't come on down!",PLEASE,down[w],R3)]
        L+=[line(208,'Living Records, turn around!','liv/lˈɪv ing/ɪŋ rec/ɹˈɛk ords/ɚdz turn/tˈɜɹn a/ə round/ɹˈaʊnd',(*G1[w],*(x for x in (G1[w][2],G1[w][1],G1[w][0]))))]
        L+=[line(216,"Please, oh please, don't come on down!",'please/plˈiz oh/oʊ please/plˈiz dont/dˈoʊnt come/kˈʌm on/ˈɑn down/dˈaʊn',tg[w])]
        for b,h in((120,0),(124,0),(128,1),(132,1)): m=oo[w][h][(b//4)%2]; L+=[line(b,'ooh.','ooh/ˈu',(m,),[(0,3.7)])]
        P[w]=L
    for w,n in dict(s=69,a=65,t=60,b=53).items(): P[w]+=[line(136,'Living Records!',LIV,(n,n,n+3 if w!='b' else n-5,n),RL)]       # cut off after "Living"
    return P
CUT2=137.1
# ---- chords, two beats each
CH=dict(Dm=(38,(57,62,65,69)),Gm=(43,(58,62,65,67)),A7=(45,(55,61,64,67)),F=(41,(57,60,65,69)),Bb=(46,(58,62,65,69)),C7=(36,(58,60,64,67)),G=(43,(59,62,67,71)),Em=(40,(59,62,64,67)),C=(36,(60,64,67,71)),D7=(38,(57,60,66,69)))
def bars(s): return [c for q in s.split() for c in(q.split('/')*2)[:2]]
V='Dm Dm Gm Gm A7 A7 Dm/A7 '
CHORDS=bars('Dm Bb A7 A7 '+V+'Dm/C7 '+'F F Bb Dm F Bb C7 C7 Bb C7 F/C7 F '+'F F '+V+'A7/C7 '+'F F Bb C7 F '+'Bb F Gm Dm Bb C7 '+'C7 C7 D7 '+'G Em C D7 G Em C/D7 G/D7 Em C D7 D7')
# ---- spoken: name, beat, what
SAY=[('welcome',4.2,'Welcome to Living Records.'),('once',10.4,'You may listen... once.'),('hum',100.5,'We do not hum.'),('heard',138.3,'No. You have heard that one.'),('lovely',148.5,'It was lovely.'),('beautiful',186.6,'Beautiful.'),('now',240,'You have now heard this song.'),('thanks',247.5,'Thank you... for not coming.')]
END=265 if FILM else 258
