# Volume 2's pictures with the people of chapter 10. Append this block to the end of film10/panels.py (Crime of Fashion's workspace,
# see ../../source/film10/HANDOFF.md) and run   bash film10/render.sh wel3 lineup3 window3
# 'wel3' = page 4, the splash. 'lineup3' = the man in the barrel and the man in the tie for the line-up, on the same scale as lineup2.
# 'window3' = the Fashion Police behind the glass, over the line-up.

DOWN = lambda X: X.hands(**{k: X.H([.40, .08, -.34], (.5, .3, -.8), (0, -.1, -1), 14, pole=(.4, -.6, -.8)) for k in 'RL'})      # his arms can not hang straight, there is too much of him
W3 = dict(s=(13.0, .65), o=(12.20, -.93), w=(12.78, 2.36), k=(11.55, -.28), j=(11.45, 2.36), h=(10.6, -1.75), q=(10.1, .32), l=(9.6, -1.30), c=(9.0, 2.5), b=(8.4, -.15), a=(8.2, 2.3))
def town3():
    import shots as X
    hx = (W3['s'][0] + .5, .70); lk = lambda x, y, z=1.5: X._at(x, y, z); fl = lambda y: WK if y > -.1 else 0; D = dict(vo=[], say=[], cast='hqlcb', cam=dict(focus=(12.3, .7, 1.4)))
    D['hero'] = X.WLK(W3['s'], 90, .05, clip='37_01', time=.60, z=WK, look=lk(16.6, .2, 1.1))
    for k, yaw in dict(h=104, q=70, l=100, c=80, b=88, a=78).items(): D[k] = X.P(W3[k], yaw, z=fl(W3[k][1]), look=lk(*hx, 1.7))
    D['o'] = X.P(W3['o'], 78, z=0, look=lk(14.9, .1, 1.3), hands=DOWN(X), face={'shock': [[0, .6]]})
    D['w'] = X.ST(W3['w'], 72, look=lk(15.2, .6, 1.3), hands=X.hands(L=X.H([.30, .18, .30], (.1, .1, 1), (0, 1, 0), 5, pole=(1, -.1, -.6))), face={'smile': [[0, 1.]]})
    D['k'] = X.P(W3['k'], 90, z=X.PF, look=lk(15.0, -.1, 1.5), hands=X.hip, face={'frown': [[0, .5]]})
    D['j'] = X.BT(W3['j'], 80, look=lk(15.0, .6, 1.5), hands=X.hip)
    D['fill'] = [((14.9, -1.2, 2.6), (12.6, -.95, 1.2), .7, 40, (1, .85, .65)), ((15.1, 1.7, 1.9), (12.80, 2.5, 1.5), .7, 70, (1, .85, .65)), ((12.9, .6, 3.2), (11.1, .7, 1.3), .7, 60, (1, .8, .75))]
    return D
P['wel3'] = dict(s='S17', t=1.0, cam=dict(at=(15.3, .20, 1.10), look=(11.9, .87, 1.42), lens=22), set=town3, drop=('w', 'vo', 'say', 'fcar'), box=(0, 0), res=(2138, 2200), roll=3, hide=('street_lamp', 'tree_small'), face={'Skin.004': .32}, fcut=(.05, .90), fig=12)

LX3 = (10.0, 12.0)      # far enough apart to cut
def lineup3():
    import shots as X
    cam = lambda x, z=1.6: X._at(x, -11.8, z); D = dict(vo=[], say=[])
    D['o'] = X.P((LX3[0], 1.2), 0, z=WK, look=cam(LX3[0]), hands=DOWN(X), face={'shock': [[0, .5]]})
    D['w'] = X.P((LX3[1], 1.2), 0, z=WK, look=cam(LX3[1]), hands=X.hands(L=X.H([.27, .20, .30], (.1, .1, 1), (0, 1, 0), 5, pole=(1, -.1, -.6))), face={'smile': [[0, 1.]]})
    D['fill'] = [((x + .8, -2.2, 2.6), (x, 1.2, 1.2), 1., 90, (1, .93, .84)) for x in LX3]
    return D
P['lineup3'] = dict(s='S17', t=1.0, cam=dict(at=(11.0, -11.8, 1.1), look=(11.0, 1.2, 1.1), lens=57 * 4276 / 2400), set=lineup3, drop=('w', 'vo', 'say', 'fcar'), fn=only('o', 'w', things=('barrel',)), solid=1, box=(0, 0), res=(2400, 2400), roll=0, fig=12)

def window3():
    import shots as X
    D = dict(vo=[], say=[]); D['k'] = X.BT((10.62, 1.3), 6, look=X._at(10.9, -3.0, 1.2), hands=X.hip, face={'frown': [[0, .5]]}); D['j'] = X.BT((11.42, 1.34), -8, look=X._at(12.6, -3.0, 1.1), hands=X.hip, face={'smile': [[0, .6]]})
    D['fill'] = [((11.0, -1.6, 2.5), (10.8, 1.3, 1.6), .8, 90, (1, .93, .84))]
    return D
P['window3'] = dict(s='S17', t=1.0, cam=dict(at=(11.02, -2.6, 1.62), look=(11.02, 1.3, 1.64), lens=58), set=window3, drop=('w', 'vo', 'say', 'fcar'), fn=only('k', 'j'), solid=1, box=(0, 0), res=(1900, 700), roll=0, face={'Skin.001': .32}, fcut=(.05, .90), fig=12)
