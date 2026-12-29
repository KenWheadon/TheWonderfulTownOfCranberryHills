"""The ad pictures: which finished short, which shot, which moment, and the camera for the ad.
drop: people and things of the shot left out, so the picture is about the one business. hide: objects left out ('=' for an exact name).
mk: small changes to the shot. fn: last changes in the scene. res: size in the book, in pixels at 300 dpi."""
quiet=lambda s,S:s.pop('vo',None)      # nobody talks in a print ad
def gary(s,S): quiet(s,S); s['g']['talk']=0
def burgers(s,S): quiet(s,S); s['stack']=(-2.,-1.)      # the money is on the counter already
def root(o): return o if o.parent is None else root(o.parent)
def clear_table(bpy,V):      # his date's table, with everything on it
    for o in bpy.data.objects:
        if o.type!='MESH' or root(o).name=='Gary': continue
        b=[o.matrix_world@V(c) for c in o.bound_box]; c=sum(b,V())/8
        if abs(c.x)<.55 and abs(c.y)<.55 and c.z>.5 and max((x-c).length for x in b)<.3: o.hide_render=True
JOBS={
 # page 138
 'pizza':dict(film='i-saw-that',shot='S07',t=1.45,res=(1010,690),drop=('e',),mk=quiet,cam=dict(at=(.75,-1.35,1.62),look=(.15,.85,1.66),lens=30)),
 'rugs':dict(film='rug-pull',dir='rug',shot='S01',t=1.6,res=(1060,470),hide=('Actor','bag','crumb','puff','Rug','Fringe'),cam=dict(at=(.2,-7.2,1.6),look=(.2,3,2.75),lens=34)),
 'dennis':dict(film='rug-court',shot='S16',t=.5,res=(590,470),mk=quiet,cam=dict(at=(1.35,.50,1.40),look=(-.5,1.02,1.62),lens=36)),
 'mart':dict(film='return-window',shot='S02',t=.6,res=(530,370),mk=quiet,hide=('=Actor','Haunt'),cam=dict(at=(.42,-.50,1.42),look=(.02,1.1,1.70),lens=26)),
 'laundry':dict(film='loose-change',shot='S02',t=1.5,res=(530,370),drop=('c',),mk=quiet,cam=dict(at=(2.20,1.05,1.62),look=(3.9,.66,1.46),lens=29)),
 'shoes':dict(film='tandem',dir='tandem',shot='S18',t=.3,res=(530,370),cam=dict(at=(.6,-4.6,1.6),look=(1.15,3,2.05),lens=37)),
 # page 176
 'melikoi':dict(film='served-cold',shot='S19',t=1.0,res=(560,560),mk=quiet,cam=dict(at=(.40,-.12,1.40),look=(.02,1.44,1.62),lens=56)),
 'gary':dict(film='duck-machine',shot='S04',t=.9,res=(580,760),mk=gary,hide=('table','cloth','candle','lathe','chair'),fn=clear_table,zoom=1.28,shift=-.13),
 'ducks':dict(film='duck-machine',shot='S08',t=.4,res=(580,300),mk=quiet),
 'bank':dict(film='shell-company',shot='S06',t=.9,res=(560,586),drop=('g',),mk=burgers,zoom=1.22,shift=-.07),
 'sushi':dict(film='omakase',shot='S09',t=.4,res=(820,570),drop=('animals',),hide=('=lantern.001','=Lan.001'),cam=dict(at=(.30,1.60,1.50),look=(0,-.4,1.52),lens=42)),
 'diner':dict(film='lunch-ends-at-two',shot='S14',t=1.0,res=(820,570),mk=quiet,cam=dict(at=(2.98,.62,1.60),look=(1.72,-1.2,1.80),lens=28)),
}
