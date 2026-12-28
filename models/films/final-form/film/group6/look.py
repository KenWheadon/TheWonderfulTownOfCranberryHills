from common import *
C=c2.Clerk();S=c2.SewerMan()
def z(nm):
    def f(t):
        for o in FN.objs.values():pass
        if nm[0]=='s':
            use_steps();sclock(4,40);doors(1);x,y=-.35,-.12;O=OFF['steps'];FN.show(True);S.show(False)
            FN.put(O.x+x,O.y+y,0,z=O.z+.87-FN.pz,legs=(-80,42),lean=14,look=(0,14),spread=40);[FN.rot('foot_'+k,x=32) for k in 'lr'];FN.sides();FN.done(t);burning(t);C.show(True);C.put(O.x+.45,O.y+-.40,0,z=O.z+.6,sit=True,lean=6)
            C.apply({});dict(sw=lambda:cam((3.2,-7.5,1.5),(0,1,2.4),24,fs=8),sm=lambda:cam((.1,-3.6,1.5),(.05,0,1.45),35,fs=4),sd=lambda:cam((-1.8,-1.9,1.5),(1,7,1.6),28,fs=5))[nm]()
        else:
            use_lobby();clock(4,24);O=OFF['lobby'];C.show(False);FN.show(True);FN.put(O.x+1.0,O.y+5.4,150,look=(0,8));FN.sides();FN.done(t);burning(t);S.show(True);S.stand(O.x,O.y+7.75,yaw=180,tail=[(O.x,O.y+6.5),(O.x-2,O.y+4),(O.x-1,O.y+0),(O.x-3,O.y-3)],length=12,arms='counter',t=t);S.apply({})
            dict(la=lambda:cam((1.5,-8.2,1.2),(0,4,2.2),22,fs=8,off='lobby'),lb=lambda:cam((.6,.5,.35),(-.5,-9,.9),24,fs=6,off='lobby'),lc=lambda:cam((-2.8,4.2,1.6),(.6,7.8,1.4),32,fs=4,off='lobby'))[nm]()
    return f
finish([(n,.5,z(n)) for n in('sw','sm','sd','la','lb','lc')])
