"""The shot list of "Rugnarok". Lengths in seconds; the pictures are built by the functions of the same name in film.py."""
SHOTS=[
 dict(id='S01',s=4.6,title='Something under downtown',size='Wide',text='An empty avenue, orange with cheese dust. A loop of something enormous slides over the rooftops. It is made of rugs.',board=[2.6]),
 dict(id='S02',s=5.7,title='The Rug Market',size='Low wide',text='After every rug in the world fell on them, the Cheeto Clown got up. All of the rugs got up too.',vo=[('c41',.35)],board=[3.4]),
 dict(id='S03',s=3.4,title='Lunch',size='Close-up',text='They are still snacking. The snacks got bigger: that is a city bus.',vo=[('c42',1.05)],board=[.75]),
 dict(id='S04',s=3.2,title='One man walks the other way',size='Low wide',text='Everyone ran. One man strolls towards it.',board=[1.7]),
 dict(id='S05',s=3.3,title='My regular day',size='Medium close-up',text='Sushi Man had plans.',vo=[('s41',.25)],board=[2.1]),
 dict(id='S06',s=4.0,title='A spare seat',size='Medium wide',text='A bell. A squeal of brakes. The pig man, his tandem and his four legs.',vo=[('p41',1.35)],board=[2.6]),
 dict(id='S07',s=4.2,title='Charge',size='Tracking',text='The pig pedals both sets of pedals. Sushi Man stands on the back saddle, naturally.',vo=[('p42',.3)],board=[2.2]),
 dict(id='S08',s=4.0,title='Rug tentacles',size='Wide, from behind',text='Rolled rugs the size of trains slam into the road. The tandem weaves between them.',board=[1.35]),
 dict(id='S09',s=1.8,title='Omakase',size='Medium',text='He throws one piece of magic sushi.',board=[.85]),
 dict(id='S10',s=4.6,title='One sushi?',size='Close-up',text='Right in the mouth. Poof! The magic makes one very small duck.',vo=[('c43',2.0)],board=[2.7]),
 dict(id='S11',s=3.7,title='Rug pull!',size='Wide',text='The road they are riding on is a rug. The clown has the other end.',vo=[('c44',.1)],board=[1.1,2.9]),
 dict(id='S12',s=3.4,title='We should sell',size='Medium two-shot',text='They land. The pig man would like out of this position.',vo=[('p43',0.)],board=[1.2]),
 dict(id='S13',s=4.4,title='Diamond hands',size='Close-up',text='Sushi Man never sells. He raises his hand, and it turns to diamond.',vo=[('s42',.2)],board=[3.9]),
 dict(id='S14',s=3.0,title='Shiny',size='Medium close-up',text='So do the pig man\'s.',vo=[('p44',.05)],board=[2.3]),
 dict(id='S15',s=3.4,title='The catch',size='Low wide',text='A fist the size of a car comes down. Four diamond hands stop it.',board=[.55,1.6]),
 dict(id='S16',s=4.0,title='Never sell!',size='Low close-up',text='The biggest clown in the world cannot get its fist back.',vo=[('c45',-.35),('s43',1.95)],board=[2.7]),
 dict(id='S17',s=3.8,title='Hold on tight',size='Wide',text='Sushi Man finds the end of the Omega Thread sticking out. He holds it. The pig man pedals.',vo=[('p45',.15)],board=[2.0]),
 dict(id='S18',s=4.6,title='My portfolio',size='Wide',text='It unravels. Rug after rug whirls off, and the clown gets smaller and smaller.',vo=[('c46',.25)],board=[1.0,3.0]),
 dict(id='S19',s=3.2,title='The crash',size='Very wide',text='Every rug in the world lets go at once and comes down on the city.',board=[1.3]),
 dict(id='S20',s=3.6,title='Are we up?',size='Medium',text='In the middle of the heap sits one normal-sized clown with one normal-sized Cheeto.',vo=[('c47',.35)],board=[1.7]),
 dict(id='S21',s=8.2,title='That is the point',size='Medium two-shot',text='A diamond high five. Clink. It stays a high five.',vo=[('p46',1.75),('s44',4.75)],board=[1.0,5.6]),
]
START={}; _t=0
for s in SHOTS: START[s['id']]=_t; _t+=s['s']
TOTAL=_t
