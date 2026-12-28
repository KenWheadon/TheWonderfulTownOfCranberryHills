CK=(4,58)
def start(fin=True):
    FXL.clear();BURN(1);crewfill(0)
    if KITSET:use_steps();doors(1);sclock(*CK)
    for o in PEOPLE:o.hide_render=True
    for o in PL:o.hide_render=False
    for c in CG:c.off()
    for p in PNS:p.off()
    FN.show(fin)
def fput(t,x=-.42,y=2.02,yaw=14,look=(0,10),lean=4,**k):FN.put(120+x,y,yaw,z=H0-FN.floor,look=(look[0]+1.2*math.sin(t*.9),look[1]+1.0*math.sin(t*1.3)),lean=lean,**k)
BUR=.09
def flat(x=PX,y=PY-.02,yaw=180,z=PZ+.006,**k):ST.place(Matrix.Translation(W(x,y,z))@Matrix.Rotation(math.radians(yaw),4,'Z'),burnt=BUR,wet=k.pop('wet',1),bend=.4,**k)
def eel(t,x=.52,y=1.98,yaw=-16,lean=2,say=None,off=0,**k):EE.show(True);EE.put(120+x,y,yaw,z=H0-EE.floor,lean=lean);EE.sides();bear.fried(EE,True);EJ.pose(t,say=say,off=off,**k)
def who(a,x,y,yaw,look=(0,0),lean=2,z=None,**k):a.show(True);a.put(120+x,y,yaw,z=(H0 if z is None else z)-a.floor,look=look,lean=lean,**k)
def eyeof(E,i=0):
    o=E.fh.eyes[i]['obs'][0];return o.matrix_world@(sum((v.co for v in o.data.vertices),Vector())/len(o.data.vertices))
