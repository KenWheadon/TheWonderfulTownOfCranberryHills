# Volume 2's new pictures for the pages around the chapters. Append this block to the end of film7/panels.py
# (Noise Complaint's workspace, see ../TODO.md, "Render the new pictures") and run
#   python film7/comic.py wel2 lineup2 && python film7/ink.py wel2 lineup2
# 'wel2' = the first splash, not used now (see book_panels10.py). 'lineup2' = the line-up spread, 284 and 285; lineup.py puts the wall and the plates round it.

LX2 = lambda i: 8.89 + .80 * i
def notmine(bpy, R):      # the sack, at his feet
    for m in bpy.data.materials:      # white drums, so that they show in front of his trousers
        if m.name.startswith('BongoWood'):
            b = m.node_tree.nodes['Principled BSDF']; s = b.inputs['Base Color']; [m.node_tree.links.remove(l) for l in list(s.links)]; s.default_value = (.95, .95, .92, 1)
    import hunt; q = hunt.sack(); q.location = (LX2(8) + .44, 1.00, WK + .62); q.rotation_euler = (0, 0, 0)
def lineup2():
    import shots as S, hunt, noise as NO      # hunt.py and roots.py come from Root Cause's film/
    NO.MAKE['k'] = lambda d: hunt.burglar()
    W = S.WK; Y = 1.2; cam = lambda i, z=1.6: S.at_(LX2(i), -11.8, z)
    D = dict(hero=S.P((5.0, -3.0), 0, z=0), vo=[])
    for i, k in enumerate('bclq'): D[k] = S.P((LX2(i), Y), 0, z=W, look=cam(i))
    for i, k in enumerate('uhpek', 4): D[k] = S.P((LX2(i), Y), 0, z=W, look=cam(i))
    D['bongos'] = (LX2(0), Y - .36, W); D['prop'] = S.CB + S.BG      # everybody brings what they were reported for
    D['c']['hands'] = S.hands(L=S.H([.02, .30, -.10], (-.8, .4, .1), (-.1, -1, 0), 30)); D['p']['hands'] = S.hug; u = lambda: S.H([.26, .28, .10], (.1, .2, 1), (0, 1, 0), 3, pole=(1, -.1, -.7)); D['q']['hands'] = S.hands(R=u(), L=u())
    return D
P['lineup2'] = dict(s='S37', t=1.0, cam=dict(at=(12.20, -11.8, 1.1), look=(12.20, 1.2, 1.1), lens=57), fn=notmine, set=lineup2, drop=('police', 'vo', 'n', 'k', 'j', 'cam_'), box=(0, 0), res=(4276, 2400), roll=0, hide=('street_lamp', 'tree_small', 'revolver', 'gun'), ground='white', nofg=('s',), fgr=('sack', 'bongos', 'chipbag', 'baguette'))

# everybody from the four hundred complaints, out in the street, very quiet. Shrimp Detective walks through the middle
W2 = dict(s=(13.0, .65), b=(12.9, 2.05), c=(10.3, 2.25), l=(12.6, -.95), q=(11.6, 2.35), u=(10.9, -.35), h=(12.1, -.55), p=(9.9, -.05), e=(8.9, 1.2), k=(9.0, .35), j=(9.0, 2.3))
def town2():
    import shots as S
    W = S.WK; hx = (W2['s'][0] + .5, .70); lk = lambda x, y, z=1.5: S.at_(x, y, z); D = dict(vo=[], cam=dict(focus=(12.3, .7, 1.4)))
    D['hero'] = S.WLK(W2['s'], 90, .05, clip='37_01', time=.60, z=W, look=lk(16.6, .2, 1.1))
    for k, yaw in dict(b=62, c=78, l=112, q=70, u=96, h=104, p=92, e=84, k=90, j=80).items(): D[k] = S.P(W2[k], yaw, z=W if W2[k][1] > -.1 else 0, look=lk(*hx, 1.7))
    return D
P['wel2'] = dict(s='S06', t=1.0, cam=dict(at=(15.3, .20, 1.10), look=(11.9, .87, 1.42), lens=22), set=town2, drop=('b', 'vo'), box=(0, 0), res=(2138, 2200), roll=3, hide=('street_lamp', 'tree_small'))

# page 1, the title: Shrimp Detective slurps one very long noodle (Ken, December 29). The noodle runs from his mouth, down over the coat, round and up to his hand
def slurped(bpy, R):
    import numpy as np, mel as ME, spag
    a = R.A['s']; t = R.pt; m = np.array(a.mouth(t)); h = np.array(a.grip('Right', t).translation); print('MOUTH', m, 'HAND', h)
    K_ = np.array([m + (-.07, 0, .004), m + (-.02, 0, -.006), m + (.02, -.002, -.022), m + (.055, .012, -.085), m + (.08, .06, -.19), m + (.10, .10, -.31), m + (.11, .05, -.42), m + (.12, -.08, -.45), m + (.12, -.20, -.37), h + (.030, .03, -.10), h + (.012, 0, 0), h + (.0, -.03, .05), h + (.02, -.085, .04), h + (.03, -.110, -.05), h + (.03, -.080, -.13), h + (.03, -.075, -.20), h + (.03, -.105, -.25)])
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(K_, axis=0), axis=1) ** .5)]; from scipy.interpolate import CubicSpline
    N = 260; P = CubicSpline(d, K_)(np.linspace(0, d[-1], N)); s = ME.Skin((1, N), .0092, spag.pasta(), 14, sauce=-1.); s.put([P])
def title2():
    import shots as S
    pinch = S.hands(R=S.H([.27, .36, .06], (-.05, .45, .9), (-.7, -.5, 0), 58, pole=(1, -.1, -.7)))
    return dict(vo=[], hero=S.ST((12.4, .75), 90, look=S.at_(14.6, .42, 1.62), hands=pinch, face={'oo': [[0, 1.1]], 'shock': [[0, .3]]}))
P['title2'] = dict(s='S06', t=1.0, cam=dict(at=(13.52, .50, 1.40), look=(12.4, .68, 1.80), lens=33), set=title2, fn=slurped, drop=('b', 'vo'), box=(0, 0), res=(2138, 3075), roll=-5, hide=('street_lamp', 'tree_small', 'tail'))

# the cover wrap's three figures, each cut out on nothing: cv_s slurps, cv_b plays the bongos, cv_q leans on a wall that is not there
def cvs():
    d = title2(); d['fill'] = [((14.2, -.6, 2.7), (12.4, .75, 1.5), .7, 22, (1, .85, .65)), ((13.6, 2.4, 2.2), (12.4, .75, 1.5), .6, 8, (.7, .84, 1))]; return d
P['cv_s'] = dict(s='S06', t=1.0, cam=dict(at=(13.95, .52, 1.52), look=(12.4, .66, 1.63), lens=44), set=cvs, fn=seq(slurped, only('s', things=('runner_skin',))), solid=1, drop=('b', 'vo'), box=(0, 0), res=(2400, 3000), roll=0, hide=('tail',))
def cvb():
    import shots as S
    return dict(vo=[], fill=[((11.2, .2, 1.9), (11.75, 2.35, 1.55), .6, 60, (1, .9, .75))], b=dict(look=S.at_(11.0, -1.0, 1.65), face={'smile': [[0, .9]]}, lean=lambda t: (6, 4)))
P['cv_b'] = dict(s='S05', t=1.25, cam=dict(at=(11.30, -.55, 1.45), look=(11.75, 2.15, 1.30), lens=74), set=cvb, fn=only('b', things=('bongos',)), solid=1, drop=('vo',), box=(0, 0), res=(1500, 1900), roll=0)
def cvq():
    import shots as S
    flat = lambda z: S.H([.21, .40, z], (0, .10, 1), (0, 1, 0), 2, pole=(1, -.1, -.7))
    return dict(vo=[], q=dict(look=S.at_(8.05, .2, 1.68), hands=S.hands(R=flat(.20), L=flat(.06)), face={'shock': [[0, .7]]}, lean=lambda t: (9, 3)))
P['cv_q'] = dict(s='S15', t=1.0, cam=dict(at=(7.95, -.75, 1.50), look=(8.34, 1.9, 1.36), lens=74), set=cvq, fn=only('q'), solid=1, drop=('vo',), box=(0, 0), res=(1500, 1900), roll=0)
