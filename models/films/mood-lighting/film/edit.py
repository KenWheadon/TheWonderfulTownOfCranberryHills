"""the recut: (source shot, from, to) in that shot's own seconds; zoom=(start,end), hit=[source times], c=name"""
def e(c,s,a,b,**k): return dict(c=c,s=s,a=a,b=b,**k)
EDL=[e('book','S01',.95,4.05,zoom=(1.0,1.07)),e('candle','S02',0.2,2.7,zoom=(1.08,1.16)),e('out','S03',0.8,4.0,zoom=(1.0,1.18)),e('dark','S04',0.6,3.6),
 e('ask','S05',1.1,5.9,zoom=(1.0,1.12),title=(1.15,2.5)),e('lighter','S06',.2,1.8,zoom=(1.0,1.1)),e('click','N1',0,2.7,hit=[.3]),e('noamb','N2',0.1,2.5),
 e('torchQ','S08',1.8,5.79,zoom=(1.0,1.08)),e('fwoosh','N3',0,2.9,hit=[.28]),e('close','S09',0.4,2.5,zoom=(1.12,1.0)),
 e('anything','S10',0.2,4.6,zoom=(1.0,1.3),hit=[2.95]),e('street','N4',0,3.4,hit=[.3,.8]),e('kevin','S12',0,2.45,zoom=(1.0,1.12),hit=[1.2]),e('thanks','S12',2.45,4.4,zoom=(1.3,1.3),fx=.78,fy=.38),
 e('need','S13',0.3,4.55,zoom=(1.0,1.08)),e('matches','S14',0.9,6.2,zoom=(1.0,1.2)),
 e('hotel','S16',0.9,3.2,zoom=(1.0,1.2),fy=.3),e('bowl','S17',0.8,3.0),e('books','S18',0.7,3.3,zoom=(1.0,1.15)),e('guests','S19',.25,4.25),e('grab','S20',0.35,3.9,zoom=(1.0,1.2),fx=.3),e('police','S21',.8,4.35,zoom=(1.0,1.2),fy=.3),
 e('run','N5',0,2.4),e('behind','N6',0,2.2),e('fire','N7',0,2.8,hit=[.25,1.15]),e('snail','N8',0.1,2.4),
 e('match','S22',.45,2.9),e('amb','S23',0.9,3.2),e('chapter','S24',0.6,5.6,zoom=(1.0,1.1))]
START={}; t_=0
for x in EDL:
    x['f0']=round(x['a']*24); x['n']=round((x['b']-x['a'])*24); x['a']=x['f0']/24; x['len']=x['n']/24; START[x['c']]=t_/24; x['t']=t_/24; t_+=x['n']
TOTAL=t_/24
