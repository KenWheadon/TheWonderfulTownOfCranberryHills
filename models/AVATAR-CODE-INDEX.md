# Code index of the avatar films

Every reusable module of the films in [AVATAR-FILMS.md](AVATAR-FILMS.md), taken from the newest film that has it. Shot lists, renderers and sound are per film and not listed. In `sets`, `props`, `cast` and `people` the content differs from film to film, so look in [SETS-AND-PROPS.md](SETS-AND-PROPS.md) and [CHARACTERS.md](CHARACTERS.md) for the right one.

Made by reading the code. `python models/tools/code_index.py` rebuilds it.

## alib

[`films/burger-crash/film/alib.py`](films/burger-crash/film/alib.py)

- `put(b, t, x, g=1, pan=0)`
- `wav(p, rate=1.0)`
- `ring(fs, ds, gs, s=1.5)`
- `thud(f=80, d=0.09, s=0.4)`
- `end(n)`
- `bubble(t0, g=0.2, f=None, pan=0)`
- `room(x, w=0.35, d=0.25)`
- `snap(t0, g=1, muf=None, pan=0)`
- `tick(t0, g=0.2, f=2600, pan=0)`
- `clatter(t0, g=0.2, pan=0)`
- `swish(t0, d, lo, hi, g, pan=0)`
- `splat(t0, g=0.25)`
- `scratch(t0, d, g=0.1)`
- `puff(t0, d=0.8, g=0.1, pan=0)`
- `suck(t0, d, g=0.1)`
- `crisp(t0, d, g, rate=60)`
- `cough(t0, g=0.8)`
- `whoosh(t0, d, g, lo=60, hi=900)`
- `fire(a, b, g)`
- `wind(a, b, g)`
- `pluck(m, d=1.2, b=0.5)`
- `walk(t0, t1, beat, g, mel=1, start=0, shake=1)`
- `hit(t, ms, g)`
- `pad(t0, d, ms, g)`
- `rev(x, w)`

## bath

[`films/bean-can-woman/film/bath.py`](films/bean-can-woman/film/bath.py)

```
The bathroom, the bean can, beans, rug, clippers and the news desk.
```

- `beanpic(d, x, y, s, a, c)`
- `textures()`
- `imat(name, path, rough=0.4, emit=0, coat=0)`
- `tilemat(name, c1, c2, grout, size, axes, rough=0.18, offset=0, ratio=1, bump=0.5)`
- `empty(coll, name, parent=None)`
- `curtain(k, mat)`
- `set_curtain(o, x0, x1, bulge=None, t=0)`
- `room(coll)`
- `beanmats()`
- `saucem()`
- `beanmeshes()`
- `blobmesh(name, seed, mat, h=0.05)`
- `can(coll, bm)`
- `rugobj(coll)`
- `set_rug(o, u, beans, x0=RUG[0], y0=RUG[1])`
- `clippers(coll)`
- `desk(coll)`

## bear

[`films/final-form/film/kit/bear.py`](films/final-form/film/kit/bear.py)

```
Final Form kit: Tracksuit Crab in all his gummy shapes, and the steel that goes with him. Metres, z up, everything faces -Y at yaw 0.

    from cast import *
    from bear import *
    b=Bucket(); g=Tongs(); c=BearCrab(); m=Mould(); l=Lint()      # each is built only when made
Every class has .objs (all objects, for pass_index or show loops) and show(on). Pose once per frame; nothing depends on the frame number.

BUCKET  34 cm high, 36 cm across. Call order each frame: at() or hang(), lid(), gum(), pour().
    b.at(x,y,z,yaw=0,pitch=0,roll=0,handle=78)    stands on x,y,z; pitch>0 tips it toward its front; handle 0 upright, 90 down at the back
    b.hang(p, yaw, swing, side)                   hangs from a hand at p;  b.grip() is the wooden grip, use it with actor.hold(k,b.grip())
    b.lid(k)                                      0 shut, .1 a crack, 1 open behind, None gone;  b.lid(0,M=matrix) free lid;  b.lidgrip()
    b.gum(t, level=.7, say='s5_02', off=1.2, look=(x,y,z), lid=.5, brow=0, rise=0, face=1, wob=0, boil=0)
          rise 1 lifts the face out so that a low camera sees him over the rim; face 0..1 lets eyes and mouth sink or surface; wob for the subway and running
    b.pour(target, k0, k1, r=.016, t=t)           stream from the rim to a point; k1 0..1 starts it, k0 0..1 ends it. Tip with at(pitch=100..120) and lower the level
TONGS   66 cm. g.at(grip point, toward, side, open=0..1) or g.follow(actor,'r',toward,side,open) after actor.hold(). g.tip()
    sheet.matrix_world=g.paper(up=(0,0,1))        matrix with its origin in the middle of the gripped edge, +Y up the sheet, +Z its face
BEARCRAB  1.83 m, faces -Y. One call per frame: c.pose(x,y,yaw,z, t=t, ...); t drives the jelly wobble. About 6 s at 1280x720 x3 samples on 2 threads. Put a window or a lamp behind him.
    dist=metres walked (you move x,y yourself), run=0..1; walk=0..1 fades the step in and out; lean, twist, roll, crouch, head=(yaw,pitch,roll) with pitch>0 down, yaw>0 to his left
    l= / r=  arms: 'mould' (on the belly, default) 'side' 'up' (paw held up to be looked at) 'mouth' 'chest' 'wide' 'reach' 'table'
             or dict(k='up',add=(dx,dy,dz)) in body heights, or dict(p=world point of the paw, d=world direction, pole=, twist=)
             blend between two poses with c.arm('mould','mouth',k)
    say='s9_01', off=1.0  lip sync, or mouth=0..1; look=(x,y,z) eyes; lid .5 deadpan, 1 shut; brow -1..1
    bite=0|1              the bite is gone from his right paw afterwards. The gag: r=c.arm('up','mouth',k), mouth=.8 then 0, bite=1 from the snap on
    ear='on' | 'l'/'r' (left ear broken off and held in that paw) | 'off' | matrix, for example c.earmat((x,y,z),yaw,flat=True) on a table
    fall=0..1, on='front'|'back'   tips him flat about his feet; c.trip(t) gives (fall,squash,jig) for a fall that starts at t=0; jig=0..1 extra wobble
    c.glow(k) lights him from inside where nothing bright stands behind him (inside the mould .4)
    c.paw('r') world point of a paw, c.mouthc, c.eyec, c.y0
MOULD  two steel halves on a floor frame, 2 m tall with the funnel, front half hinged on his left. m.at(x,y,z,yaw); m.open(0..1); m.fill(0..1,t) shows in the brass sight glass
    outside and in the hollow; m.hole() pour target; m.cut(True) hides the front half, to watch the level climb; c.pose(**m.bear(),t=t) stands him in the hollow
LINT  l.at(p,yaw,pitch,roll) 2 cm bear with fluff, on its feet at p; pitch -90 on its back
EEL  fried(eel,True) batter, each frame or once.  ej=EelJaws(eel): after eel.put() and arms, ej.pose(t,wide=0..1,inner=0..1,bite=0..1,yaw=,pitch=,head=,say=,off=) replaces eel.done()
    then p=ej.tear(k,target,eye=0|1): k 0-.34 wells up, .34-.72 runs down the cheek, .72-1 falls to target
First run works out the shapes (15 s) and keeps them in tex/bear_*.npz.
Helpers: mouth_of(say,t,off) 0..1 mouth amount; gel(name,colour) backlit gummy material; steel_(name); Eyes (the half-lidded eyes for any face)
```

- `mouth_of(say, t, off=0, base=0.0)`
- `gel(name, c=(0.62, 0.006, 0.006), glow=0.1, rough=0.14, thin=None, trans=0.45, shadow=(0.72, 0.05, 0.03))`
- `steel_(name, c=(0.5, 0.5, 0.49), rough=0.32, scale=9, streak=(1, 1, 0.12))`
- class `Eyes(name, lidmat, iris=(0.62, 0.36, 0.05))`, methods pose
- class `Bucket(stache=True)`, methods show, at, hang, grip, lid, lidgrip, gum, pour
- class `Tongs()`, methods show, at, follow, tip, paper
- class `BearCrab(ear='l', bite='r')`, methods show, glow, jaw, front, pose, arm, trip, world, paw, earmat
- class `Mould()`, methods show, cut, at, bear, open, fill, hole
- class `Lint(size=0.02, fluff=True)`, methods show, at
- `fried(eel, on=True, bubbles=True)`
- class `EelJaws(eel)`, methods show, pose, tear

## bureau

[`films/final-form/film/kit/bureau.py`](films/final-form/film/kit/bureau.py)

```
kit/bureau.py: the Bureau of Forms. Lobby, basement, entrance steps, Form 9.  (Metres, z up.)

    from cast import *          # or props, sets ... anything that brings in kit.py
    from bureau import *        # builds nothing yet; every set is built the first time it is used (1-3 s, lobby longest)

    use_lobby(); use_basement(); use_steps()   show one set with its lights and world, hide the two others
    use_none()                                 hide all three (when your shot is somewhere else; restores your old world)
    at('lobby'|'basement'|'steps', x,y,z)      set-local point -> world Vector    (OFF[name] is the offset)
Call use_*() once at the start of every shot function, then set the state you need. State is kept between shots, so
set it every time. RULE: k is always HOW OPEN, 0 = shut, 1 = fully open. Defaults: hatches and shutter open, doors shut.
    shutter(k)        Window One's roller shutter           hatch(i, k)     basement hatch i: 0 left/Finley, 1 right/Eel
    doors(k)          entrance doors, lobby and steps       ndoor(k)        the notary's door (swings towards the desk)
    ladies(k)         the cloakroom door
    clock(h, m)       lobby and basement clocks             sclock(h, m)    clock on the facade (m may be fractional)
    serving(n)        NOW SERVING, 0..99                    soon(on, swing=0)  BACK SOON. SHOWER. (swing in degrees)
    paper(on)         all paper in lobby and basement       ropes(on)       the brass queue posts at x=+-1.5
    shafts(on)        fake light shafts in the lobby. They are transparent sheets (max 4 deep): turn off for close-ups
                      or use cycles.transparent_max_bounces >= 10 if hair cards go black in front of them
    roof(on)          False: the camera sees through ceiling and gallery-side roof beams (crane and overhead shots)
    stepz(y)          floor height of the steps set at local y;  galz(y) height of the lobby stairs/gallery at x 5.6..7
    F=Form9(); F.place(M, burnt=0, eaten=0, bend=1)    M: 4x4, sheet centred, local y up the page, local z out of the
                      front (props.frame(point, normal) gives one). Amounts 0..1 from the bottom up. F.show(False) hides
    S=strip(); S.place(M, burnt=0, wet=0, answer=False, filed=False)   the torn two-inch piece, 210 x 51 mm
Form9 and strip objects are not part of a set: show/hide them yourself. Points: DESK, NDOOR, FERN, TICKET (lobby-local).
```

- `warp(a, dx, dy)`
- `lay(c1, c2, f)`
- `pil(a)`
- `marble_a(n, seed, base, vein, st=1.0)`
- `t_floor()`
- `t_wall()`
- `t_marble()`
- `t_dmarble()`
- `t_stone()`
- `t_wood()`
- `t_paint(up)`
- `t_lino()`
- `t_road()`
- `t_smudge()`
- `t_page()`
- `poster(bg, fg, lines, art)`
- `sfont(z, b=True)`
- `t_street()`
- `t_hazy()`
- `form_page(s=1.0)`
- `strip_img(k)`
- `tex(k)`
- `glow(name, c, s, base=(0.8, 0.8, 0.8))`
- `card(name, t, s)`
- `shaftmat()`
- class `Bld(off=(0, 0, 0), seed=1)`, methods mi_, add, box, quad, lathe, tube, text, obj
- `quadbox(x0, x1, y0, y1, z0, z1)`
- `glyphs(t, bold=True, space=1.0)`
- `use_lobby()`
- `use_basement()`
- `use_steps()`
- `use_none()`
- `shutter(k)`
- `hatch(i, k)`
- `doors(k)`
- `ndoor(k)`
- `ladies(k)`
- `clock(h, m=0)`
- `sclock(h, m=0)`
- `serving(n)`
- `soon(on=True, swing=0)`
- `paper(on=True)`
- `ropes(on=True)`
- `shafts(on=True)`
- `roof(on=True)`
- `stepz(y)`
- `galz(y)`
- `panel(b, x0, x1, z0, z1, y, k='wood', X=None, fr=0.09, d=0.022)`
- `doorleaf(off, w, h, L, name, piv, k='wood', glass=False, left=True, th=0.045, kick=True, knob='brass', word=None)`
- `clockface(b, x, y, z, r, L, name, off, rim='wood', yaw=0)`
- `stack(b, x, y, z, n=12, k='paper', yaw=0, w=0.105, h=0.148, th=0.0035, top=True)`
- `cabinet(b, x0, x1, z1, y, nx, nz, X=None, dep=0.45, z0=0.12)`
- `column(b, x, y, z0, z1, r, k='marble', n=32, base=True, a0=0, a1=2 * PI, flute=0)`
- `pendant(b, x, y, z, H, r=0.19)`
- `bench(b, x, y, w, X=None)`
- `board(b, X, w, h, face, rim='brass', d=0.02, e=0.018)`
- `nosmoking(b, X, w=1.0, h=0.72)`
- `fern(b, x, y, z, seed=4, n=34, s=1.0)`
- `lobby(L, off)`
- `basement(L, off)`
- `steps(L, off)`
- class `Sheet(w, h, mats, seed=0, torn=False)`, methods show, place
- class `Form9(seed=0)`
- class `Strip(seed=3)`, methods place
- `strip(seed=3)`

## burn

[`films/eel-cave/film/burn.py`](films/eel-cave/film/burn.py)

- `burnable()`
- class `Cig()`, methods off, at
- `plight(n, e, r)`
- `firelight(t, k, g=1)`
- `gill(g)`
- `gills(s, puffv=1)`
- `mouthdir()`
- `mcig(i=0, L=0.086, ash=1, smoke=1, off=(0, 0), sp=0, sz=0, **k)`
- `hcig(i, k, g, ax, L=0.086, smoke=1)`
- `burning(t, k=1, g=1)`

## car

[`films/gummy-money/film/car.py`](films/gummy-money/film/car.py)

- `glass(name='glass', tint=(0.86, 0.9, 0.88), refl=1.0)`
- class `Kit(coll, parent=None)`, methods add, box, tube, lathe, grid
- `arc(c, r, a0, a1, n=16)`
- `dens(p, st=0.05)`
- `roundp(p, r, only=None)`
- `inp(p, q)`
- `panel(k, name, poly, holes, mat, off=0, thick=0.028, bev=0.004, st=0.05)`
- `build(coll, name='car', paint=None, police=False)`

## cast

[`films/eel-cave/film/cast.py`](films/eel-cave/film/cast.py)

- class `Actor()`, methods init, show, put, hand, grip, hold, fold, sides
- class `Fin()`, methods done, lip
- `grayt(n, c)`
- `people()`
- `talkface(line, t, off, seed=0, **f)`
- class `Pen(col, metal=0, ink=(0.01, 0.02, 0.16), gold=False)`, methods off, at
- `blob(name, m, seed, r=0.02)`

## cast2

[`films/final-form/film/kit/cast2.py`](films/final-form/film/kit/cast2.py)

```
Final Form: Sewer Man, Clerk, gnomes, Notary, anchor. Rebuilt on cast.py's Actor. Works next to `from cast import *`:

    import cast2 as c2              # or: from cast2 import *   (only the classes below)
    s=c2.SewerMan(); ...            # nothing is built before you instantiate

Every person is an Actor: put(x,y,yaw,z=,lean=,twist=,look=(yaw,pitch)), then hand(k,p,...), hold(k,p,...), reach, curl, fold, rot, and at the end
    c.apply(face)                   # face = mix(...)/talkface(line,t,off,seed,...); this also moves hats, tails, cans, props
    c.say('s3_02',t,off,seed=1,browDown=.3)   # the same with lip sync of a line, blinking and extra face values
yaw 0 faces -Y, degrees. k is 'l' or 'r'. Extra for all: gaze(x,y) turns the eyes, look_at(p) turns the head to a world point,
show(False) hides the person with everything he wears.

SEWER MAN   S=SewerMan(length=8.2)
    S.walk(route,at=None,length=8.2,end_yaw=180,arms='counter',top=1.10,t=t)   route = world floor points in walking order, ending where he stands.
        The body lies behind him on the route. Slide him by animating `at` (metres along it). length=40 or length=None (all the way back) for the long one.
        Put (x,y,z) points along the step edges for stairs. R=S.route(points) once and pass R if you call it every frame.
    S.stand(0,7.75,yaw=180,tail=[(0,6.5),(-2,4),...],length=30,arms='counter')     the same with the tail listed from him outwards
    S.walk/stand first, then hand()/hold()/rot(), then apply()/say().  arms: 'side','counter','rage','plead' with u=0..1.  tap=0..1 taps the shoe.
    S.path(points) for a free body in the air. S.tip = world point of the tail end, S.grate, S.shoe are objects. sewer_shoe() = a loose copy of the shoe.

CLERK   C=Clerk()          blouse, lanyard, badge, bob.   Clerk(shower=True) = yellow shower cap and robe (for the bathroom).  Clerk(can=False) = no can at all
    C.put(x,y,yaw,z=floor,lean=,look=)  z is the height the CAN STANDS ON. She is 1.50 m tall in it; at Window One use z=0.2 so the 1.10 m counter ends at her ribs.
    C.counter(1.10) both hands on a counter in front (put her about 0.45-0.6 m behind its near edge). C.sides() = hands on the rim (default after put).
    C.hop([(x,y),...],t,yaw=None)  hops along points, one every 0.458 s, landings at t=0.458*(n+1); returns (hop number, phase). z per point allowed (steps).
    C.put(x,y,yaw,z=step,sit=True,lean=8,look=(..)) = at rest on a step.   C.simmer(t,k) k 0..1 bubbling beans, call every frame.
    C.ribs(True) hides the can and 330 beans for counter shots; ribs(False) brings them back.   bean_can() = just the can; .e.matrix_world places it.

GNOMES  G=Gnomes(40): cheap crowd, shared meshes.  every frame: G.clear(); then G.set(i,x,y,yaw,z=0,pose='run'|'carry'|'chew'|'stand',ph=,sheet=0..1)
    run/carry: ph=metres*7.5; chew: ph=t*9+i; stand: ph=t. sheet = A4 paper in his hands, shrinking while eaten. G.grip(i), G.mouth(i) world points.
    G.stream([route,route],t,gap=.23,ground=f) runs them along paths.  Gnomes are 60-70 cm tall with the hat, running speed about 3.3 m/s.
    g=Gnome(2): one full gnome that can talk: g.put(x,y,yaw,z=); then g.run(ph) / g.carry(ph) / g.chew(t) / g.sit() or hand()/look_at(); then g.say(line,t,off) or apply().

NOTARY  N=Notary(); T=Stamp()
    N.put(...), N.hand/hold..., N.noodle(k,'r',t=t,floor=0.75), then N.apply()/N.say().  k: 0 real fingers; 0.05-0.35 the index goes; 1 all five are spaghetti.
    noodle() stays set until you change it. floor = table height for the strands to pile up on. swing=(x,y,z) pushes them. full=True: whole hand gone, sauce at the wrist.
    N.grab('r',T,(x,y,z)) stamp with its rubber face at that point, his hand round the handle (within about 0.5 m of him).   N.bite(T) holds it in his teeth, N.bite(None) stops.
    For the stamp sliding down the noodles: after apply(), T.put(N.strand('r',u),axis) with u 0..1, then let it fall. Headbutt: N.bite(T); p=N.butt(x,y,yaw,table_z,k) with k 0..1.

ANCHOR  A=Anchor()       African-American man of the Channel 8 desk, dark grey suit, microphone in his right hand
    A.put(x,y,yaw), A.report() lifts the microphone to his mouth, or A.sides(); A.lie(x,y,yaw,z=floor) face down on the floor, propped on his elbows, head up, mic at his mouth; yaw is where the head points
    (0 = towards -Y). A.brush(t) brushes off his suit. A.mic is a Mic: A.mic.put(p,axis) lays it down after A.holds(None); A.holds('r') takes it again.
```

- class `Cast()`, methods show, fix, apply, wear, say, bmat, gaze, look_at
- `sewer_shoe(scale=1.0)`
- class `SewerMan(length=8.2)`, methods route, walk, stand, path, arms, fix
- class `bean_can(lid=True)`, methods show, simmer
- class `Clerk(shower=False, can=True)`, methods put, at, sides, counter, hop, simmer, ribs, show
- class `Gnome(i=0)`, methods put, sides, run, carry, chew, sit, mouth, apply, fix
- class `Gnomes(n=40, bodies=3, seed=5)`, methods clear, set, grip, mouth, stream
- class `Stamp()`, methods matrix, put, show
- class `Notary()`, methods noodle, strand, bite, grab, apply, butt, show
- class `Mic()`, methods matrix, put, show
- class `Anchor()`, methods holds, put, mouth, report, lie, brush, fix, show

## cave

[`films/eel-cave/film/cave.py`](films/eel-cave/film/cave.py)

```
rock, cave tunnel, eel mountain, valley and the Finleys' dining room
```

- `fbm(p, f, o=4, g=0.5)`
- `attr(me, n, v, vec=False)`
- `rocknodes(nt, vec, sc=1.0, c1=(0.125, 0.112, 0.105), c2=(0.42, 0.385, 0.35), wet=0.35)`
- `rockmat(name, sc=1.0, obj=True, **k)`
- class `Group()`, methods show
- `light(n, t, loc, dr, en, col, **k)`
- `spike(name, seed, m=None, n=18, k=16)`
- `dropme(me)`
- `inst(me, name='i')`
- `wallx(y, z, g=1)`
- `crystal(m)`
- `cluster(P, nrm, n, s, seed, tn=0)`
- `mound(seed)`
- class `Bat(i)`, methods show, at
- class `Stone(act, rk, grow, objs, skip=())`, methods inject, set

## cfroom

[`films/burger-crash/film/cfroom.py`](films/burger-crash/film/cfroom.py)

- `noisy(n, c1, c2, sc, rough=0.7, stretch=(1, 1, 1), bump=0.2)`
- `emis(n, c, e)`
- `mesh(n, v, f, m, smooth=False, uv=None)`
- `box(n, x0, x1, y0, y1, z0, z1, m, bev=0.006)`
- `lathe(n, pr, m, at=(0, 0, 0), k=36)`
- `ball(n, m, r=1, at=(0, 0, 0), k=24)`
- `pic(n, text, w, h, fg, bg, sub=None, size=0.5)`
- `sign(n, m, x, z, w, h, y, fr=None)`
- `lamp(p, t, e, sz, c, typ='AREA')`
- `hoard_h(x, y)`

## chars

[`films/bean-can-woman/film/chars.py`](films/bean-can-woman/film/chars.py)

```
MakeHuman (CC0) people from vrm-avatar-maker's asset files, as posable Blender characters.
```

- `loadbin(name, layout)`
- `sparse(b, n)`
- `comps(name, v)`
- `morph(body, face)`
- `conv(p)`
- `img(path, data=False)`
- `bsdf(mat)`
- `mat_tex(name, tex, rough=0.7, alpha=False, tint=None, sss=0, bump=0, bscale=400, sat=1, val=1, sheen=0, spec=0.5, flat=None)`
- class `Person(name, body, face, skin, items, eye='brown', coll=None, hide_shoes=False)`, methods mesh, reset, solve, pos, ik, arm_ik, leg_ik, key
- `rot(x=0, y=0, z=0)`
- `always(eye)`
- `make_man(coll=None, shoes=True)`
- `make_cop(coll=None)`

## chicken

[`films/the-other-side/film/chicken.py`](films/the-other-side/film/chicken.py)

```
A white hen, facing -Y. Everything is one feathered loft plus simple parts; the neck and head shift for the bob.
```

- `frame(u)`
- `surf(u, th, k=1.0)`
- class `Chicken()`, methods reg, show, pose
- `ss_(u)`
- `cyl_(n, r0, r1, m)`
- `seg(o, a, b)`

## clinic

[`films/blind-spot/film/clinic.py`](films/blind-spot/film/clinic.py)

```
The eye clinic of Blind Spot: one room far from the street. The street door is in the wall at y=Y0 (looking -Y shows it).
C=clinic() builds it. C.ob all objects, C.door the glass door (hinged), Rug() a carpet that unrolls, Puddle() beans on the floor, Bottle() eye drops, Ball() a loose eyeball.
```

- `chart_tex()`
- class `Set2()`
- `clinic(backdrop=None)`
- class `Rug(L=4.2, W=0.95)`, methods show, at
- class `Puddle(n=34, seed=3, r=0.2, spill=(0, 0))`, methods show, drip, cover, splash
- class `Bottle(k=1.0)`, methods put, show

## crab

[`films/force-of-habit/film/crab.py`](films/force-of-habit/film/crab.py)

```
Tracksuit crab, shared by the crab family film and the Dry Eye Eel adventure. Needs bpy and numpy only.

    from crab import Crab
    c = Crab('dad')                                   # cobalt tracksuit, orange-brown shell (the film star)
    c.pose(x, y, yaw=0, s=1.4, ...)                   # once per frame, nothing depends on the frame number
    c.show(False)

Faces -Y at yaw 0. s=1 is about 1.05 m to the top of the shell (eyes a bit higher), so s=2.7 is about 3 m.
pose() arguments
    z height, yaw/pitch/roll degrees (pitch>0 leans forward), crouch 0..1
    dist  metres walked (drives the legs), wdir local walking direction, default sideways (1,0)
    l, r  claws ('l' is his left, +X at yaw 0): dict(p=world point to grip, d=world finger direction, open=0..1, roll=deg)
          or dict(q=point in crab units relative to him, ...) ; None rests
    mouth 0..1 talking range is about 0..0.45, 1 is wide enough to swallow someone (about .52*s wide, .46*s tall)
    gaze (yaw, pitch) degrees, look (x,y,z) world point overrides it ; lid 0 open .. 1 shut, default .5 deadpan ; brow -1 sad .. 1 angry
    chew  phase in radians or None ; t seconds for idle motion ; warp function(world verts)->world verts applied last
voice for his line: kokoro v1.0 "bm_lewis", lang en-gb, then 2.5 semitones down by resampling (create at speed .92*2**(2.5/12)=1.063, play back at 2**(-2.5/12)).
c.mouth_world() gives the centre of the open mouth, c.grip('r') the point between the claw fingers.
```

- `rot(ax, d)`
- `nrm(v)`
- `vnoise(p, f, seed=0)`
- `tube_faces(n, k, cap=True, b=0)`
- `tube(P, R, k, up=(0, 0, 1), R2=None)`
- `bez(p, n)`
- `mat_shell(name, sat=1)`
- `mat_cloth(name, img)`
- `mat_plain(name, c, rough=0.4, coat=0, metal=0, sss=0)`
- `img_from(name, a)`
- class `Crab(name='crab', shell=(0.62, 0.17, 0.045), belly=(0.8, 0.52, 0.3), suit=COBALT, stripe=(0.9, 0.9, 0.88), stache=1.0, big='r', back=None, spines=True, eye=(0.62, 0.36, 0.05))`, methods surf, add, base, lid_faces, claw_topo, claw, md, pose, make, objs, show, mouth_world, body_pt, mat, grip

## crew

[`films/final-form/film/kit/crew.py`](films/final-form/film/kit/crew.py)

```
Firefighters, clipboard, notice paper, hose and fire engine for "Final Form". Needs cast.py (Actor) and props.py.

    from crew import *
    CR=crew()                     # dict: 'old' (chief, white helmet, moustache), 'young' (hopeful, yellow helmet), 'third' (yellow helmet)
    F=CR['old'];F.show(True);F.put(x,y,yaw,look=(yaw,pitch),lean=..);F.sides() or F.hold('r',point,d=...) ...
    F.done(t,'c0_01',offset, seed=1, face=dict(browDown=.3))   # last call each frame: pose, lip sync, helmet
    F.done(..., helmet=False) hides the helmet (scene 12, he takes it off): then HEL=F.helmet ; F.helmet_at(Matrix)
    clip=Clipboard(); F.clip(clip, up=0..1)     # chief holds it in his left hand against the forearm; up=1 reading height
    hose=Hose(); hose.path([points...], a=0, b=1)  # points from the engine to the nozzle; a..b is the part that still exists ; hose.nozzle(point, dir)
    F2.aimhose(hose, point, dir, tail=[points...])  # both hands on the nozzle
    EN=Engine(); EN.at(x,y,yaw,z=0); EN.lights(t,on=True)   # 7.6 m long along its x axis, cab at +x, 2.4 wide, 3.0 high, origin on the road under its middle
Everything starts hidden. pass_index stays 0.
```

- `turnmat(name, c, bands, arm=None, ab=(), front=None, knee=None)`
- class `Fire(name, body, face, items, skin, hel, eyes='brown')`, methods show, helmet_at, done, loc, clip, aimhose
- `helmet(col)`
- class `Clipboard()`, methods show, at
- `noticetex()`
- class `Hose(r=0.03)`, methods show, nozzle, path
- class `Engine()`, methods show, at, lights, outlet
- `stache(h, col=(0.42, 0.4, 0.38))`
- `crew(who=('old', 'young', 'third'))`

## dog

[`films/bean-can-woman/film/dog.py`](films/bean-can-woman/film/dog.py)

```
A scruffy sitting terrier: smooth SDF body, hair curves for the coat.
```

- `cap(p, a, b, r1, r2)`
- `ell(p, c, r)`
- `smin(ds, k)`
- `body(p)`
- `headf(p)`
- `mesh(f, lo, hi, h=0.0065)`
- `furmat(name, a, b)`
- `fur(name, f, v, t, n, length, flow, mat, seed, skip=None, rad=0.00055, parent=None, coll=None)`
- `obj(name, v, t, m, parent, coll)`
- `build(coll)`

## eel

[`films/blind-spot/film/eel.py`](films/blind-spot/film/eel.py)

```
Dry Eye Eel: a dry moray head and neck on a human body in a red tracksuit.
Head-local space: metres, forward = -Y, up = +Z, origin at the back of the skull.
```

- `neckprof(q)`
- `paint_eel()`
- `skinmat()`
- `crumb(rr, r, sub=1)`
- `lumps(name, L, m)`
- class `EelHead(hum)`, methods section, build_head, surfp, jaw, fin, eyes_, teeth, flakes, pose, tip
- `finmat_dry()`
- `suitmat(name)`
- class `Eel()`, methods collar, done

## env

[`films/gummy-money/film/env.py`](films/gummy-money/film/env.py)

- `nmat(name, c1, c2, scale=30, rough=0.9, bump=0.3, dist=0.004)`
- `leafmesh(name, centres, n, size, mats, rng)`
- `leafmat(name, c)`
- `build(coll, sun_dir=(0.72, -0.62, 0.36))`

## fam

[`films/wanted/film/fam.py`](films/wanted/film/fam.py)

- `light(n, t, loc, dr, en, col, **k)`
- `nkz(b)`
- class `FishP(n, body, items, hs, tint, sc_=1.0, cut=0.03, skint=None)`, methods put, done
- `family()`

## fish

[`films/eel-cave/film/fish.py`](films/eel-cave/film/fish.py)

```
Fish head that replaces a Human's head. Profiles are (y,z) in metres from the neck joint; the fish faces -Y.
```

- `uop(s)`
- `surf(u, th)`
- `paint()`
- `finmat()`
- `newm(name, co, fs, m, uv=None)`
- `gridf(a, b, wrap=False)`
- class `FishHead(hum)`, methods pose

## fx

[`films/wanted/film/fx.py`](films/wanted/film/fx.py)

```
fire, smoke, sparks and grading over the rendered EXR frames. fx.py shot...   |  fx.py still name_u ...
```

- `lin()`
- `tone(a, ex=0.24)`
- `load(p)`
- `tnoise(s, n=512)`
- `samp(N, x, y)`
- class `Sim()`, methods disc, step
- `comp(img, z, ix, A, s)`
- `grid(ix)`
- `run(A, ims, outs, pre)`

## goose

[`films/goose-toothpaste/film/goose.py`](films/goose-toothpaste/film/goose.py)

```
A deadpan Canada goose. g=Goose(); g.pose(x,y,yaw,...) per frame. Faces -Y at yaw 0, about 1.15*s tall.
```

- `feathers(n=768, rows=26, cols=22, top=(0.2, 0.15, 0.11), bot=(0.52, 0.45, 0.37), seed=1)`
- `fmat(n, img)`
- `colmat(n, rough=0.6)`
- `tuv(n, k)`
- class `Part(n, F, m, uv=None, flat=False)`, methods set
- class `Goose()`, methods show, pose

## gummy

[`films/goose-toothpaste/film/gummy.py`](films/goose-toothpaste/film/gummy.py)

```
Gummy bears and gummy boogers. Standalone: needs only bpy and numpy.
from gummy import Gummies
g=Gummies()                       # builds the meshes and materials once
o=g.bear('red', size=.022)        # new linked object, height=size metres, stands on z=0, faces -Y; colours: red orange yellow green clear
o=g.booger(i, size=.022)          # i picks one of 3 shapes: a bear that has sagged into snot
g.pile(list_of_(x,y,z), size, booger=False, seed=0)   # many instances
```

- class `Gummies(vox=0.032)`, methods bear, booger, pile

## home

[`films/eel-cave/film/home.py`](films/eel-cave/film/home.py)

- `groundz(x, y)`
- `nkz(b)`
- class `FishP(n, body, items, hs, tint, sc_=1.0, cut=0.03, skint=None)`, methods put, done
- `family()`

## human

[`films/wanted/film/human.py`](films/wanted/film/human.py)

```
MakeHuman-derived (CC0) people as Blender rigs. Local space: metres, z up, facing -Y.
```

- `Bin(p, layout)`
- `sparse(info, b)`
- `comps(name, v)`
- `morph(body, face)`
- `img(path, noncolor=False)`
- `mat(name, tex=None, color=None, rough=0.6, alpha=False, sss=0, tint=None, spec=0.5, bump=0, metal=0, coat=0, gain=1, sheen=0, bumpscale=400)`
- class `Human(name, body, face={}, items={}, skin='skin_middleage_caucasian_male.jpg', skintint=None, eyes='brown', mats={}, extra=None, headscale=1, keepface=None, shapes=True, bodycut=None)`, methods add, reset, rot, glob, pos, aim, reach, curl, apply

## jester

[`films/force-of-habit/film/jester.py`](films/force-of-habit/film/jester.py)

```
Anteater court jester. Faces -Y at yaw 0, about 1.75 m to the top of the cap. pose() once per frame.
```

- class `Part(n, F, m, uv=None, flat=False)`, methods set
- `tuv(n, k, su=1, sv=1)`
- `curve(Q, n)`
- `interp(q, x, y)`
- `colmat(n, rough=0.9, bump=0.5, sc=110)`
- `cloth(n, im, rough=0.72)`
- `harl(nu, nv, c1, c2, n=512)`
- class `Locks(n, N, m, R=4, seed=0)`, methods verts, cols
- `eyeball(c, r, fw, k=20, n=12)`
- `hemi(n=9, k=24)`
- `basis(z, x)`
- class `Jester(name='J', seed=4)`, methods show, put, world, local, pose

## kit

[`films/eel-cave/film/kit.py`](films/eel-cave/film/kit.py)

- `font(sz, bold=True)`
- `new(name, vs, fs, m, smooth=False, uv=None)`
- `box(name, x0, x1, y0, y1, z0, z1, m, bev=0)`
- `quad(name, p, m)`
- `noise_mat(name, c1, c2, scale, rough, bump=0.4, lo=0.4, hi=0.62, coat=0, sss=0)`

## lip

[`films/eel-cave/film/lip.py`](films/eel-cave/film/lip.py)

- `track(k)`
- `talk(k, t)`
- `blink(t, seed=0, every=3.1)`
- `mix(*ds)`

## llama

[`films/one-seat/film/llama.py`](films/one-seat/film/llama.py)

```
Llamas in sequin tracksuits (and a giraffe). Faces -Y at yaw 0, back about .98*s high.
```

- `colmat(n, rough=0.6)`
- `tuv(n, k)`
- class `Part(n, F, m, uv=None, flat=False)`, methods set
- `curve(P, n)`
- `interp(q, x, y)`
- `seq_tile(n=1024, k=18, seed=2)`
- `seqmat(n, suit, stripe, stimg)`
- `seqpart(n, F, m, NK, wh)`
- `ribmat(n, c)`
- `woolm(n)`
- `furm(n)`
- `back(y)`
- `backz(x, y)`
- class `Llama(name, wool=(0.8, 0.72, 0.6), face=None, suit=(0.75, 0.03, 0.25), stripe=(0.95, 0.93, 0.9), seed=1, iris=(0.16, 0.07, 0.025), chain=False, giraffe=False, band=None, necks=1.0, legs=1.0, glasses=False)`, methods girmat, show, put, pose, world, backpt, locks
- `nrm_(v)`
- class `Glints(n=90)`, methods go

## lobby

[`films/one-seat/film/lobby.py`](films/one-seat/film/lobby.py)

```
Cinema lobby. Box office counter front at y=0, ticket seller at y=.62 facing -y, street doors at y=-8.
```

- `carpet(n=1024)`
- `texm(n, a, rough=0.9, uvs=1.0)`
- `street(n=512)`
- `poster(k, title, sub, c0, x0, crop, at, wall='b')`
- `stan(x, y)`
- `rope(a, b)`

## noodles

[`films/bean-can-woman/film/noodles.py`](films/bean-can-woman/film/noodles.py)

- `cap(a, b, r)`
- `box(c, h, R=None, r=0.004)`
- `torus(c, R, ra, r)`
- `plane(z)`
- `push(P, c, rad)`
- class `Noodles(n=38, pts=22, rad=0.0031, seed=0, lmin=0.24, lmax=0.38)`, methods roots, init, step
- `tubes(P, rad)`
- `smooth(P)`
- `pasta()`
- `make_obj(nd, name, coll)`
- `set_obj(o, P, rad)`

## office

[`films/eel-cave/film/office.py`](films/eel-cave/film/office.py)

- `tex()`
- `emis(m, c, s)`
- `cyl(name, r, z0, z1, x, y, m, n=28, r2=None, smooth=True)`
- `glassy(name, tint, gl=0.1, rough=0.03)`
- class `Set()`
- `build()`
- `lights()`

## park

[`films/goose-toothpaste/film/park.py`](films/goose-toothpaste/film/park.py)

```
Golden-hour park pond, action around the origin, water behind at y>2.6
```

- `tuft(m, n=26, h=0.13, r=0.13, w=0.008)`
- `inst(me, x, y, z, s_, a)`
- `sky(n=512)`
- `frozen(x, y, yaw, s_, **k)`
- `scene_on(k)`

## people

[`films/force-of-habit/film/people.py`](films/force-of-habit/film/people.py)

- `capmesh(n, c, rx, ry)`
- class `Baby()`, methods show, pose
- `baby(p, W=np.eye(3), show=True, **k)`

## posters

[`films/wanted/film/posters.py`](films/wanted/film/posters.py)

```
Wanted posters that burn from the middle until only the edges are left; notice board; staple gun.
```

- `serif(sz, bold=True)`
- `milkart(d, cx, cy, k, ink=(44, 28, 20))`
- `postertex()`
- class `Poster(tex, seed, w=0.46, h=0.62, bend=0)`, methods hide, at, p
- `wallM(x, y, z, tilt=0)`
- `board()`
- class `Stapler()`, methods hide, at
- class `Milk()`, methods hide, at

## props (gummy-money)

[`films/gummy-money/film/props.py`](films/gummy-money/film/props.py)

```
Drain pits and grates, money, bucket, sack, candy shop and its cashier.
```

- `ptex()`
- `tube(pts, r, m, name='tb')`
- `rnd_disc(name, r, h, m, n=26)`
- `drains(G)`
- `coin(G, penny=False)`
- `note(G, seed=0, w=0.156, h=0.066)`
- `grp(name, obs)`
- `showg(r, on=True)`
- `bucket(G)`
- `sack(G)`
- `shop(G)`
- `deb()`
- `bench(G, x, y)`

## props (burger-crash)

[`films/burger-crash/film/props.py`](films/burger-crash/film/props.py)

```
burgers, fries, cartons, bags, salt, phone, bucket
```

- class `MB()`, methods lathe, poly, mesh
- `inst(me, name='i', par=None)`
- `bxv(x0, x1, y0, y1, z0, z1)`
- `burger_mesh()`
- `fry_meshes(n=7)`
- `ptex()`
- class `Bag()`, methods at
- class `Shaker()`, methods at
- class `Phone()`, methods at
- `frame(c, n, upv=(0, 0, 1))`

## props (force-of-habit)

[`films/force-of-habit/film/props.py`](films/force-of-habit/film/props.py)

- class `Prop(objs)`, methods show, at
- `jball(i)`
- `pie()`
- `hat()`
- `crown()`
- `sceptre()`
- `chicken()`
- class `Fish(i, pal)`, methods show, pose
- class `Cream(n='cream')`, methods show, set
- `nrm3(v)`
- `dollop(n, seed=0, k=14)`
- class `Blast(fish, seed=0, ng=130, wall=None, scale=1.0, name='bl')`, methods go
- `fishset(n)`

## puddle2

[`films/burger-crash/film/puddle2.py`](films/burger-crash/film/puddle2.py)

```
the crab puddle, taken from the tracksuit crab film, built round the origin so it can be moved, scaled and salted
```

- `ptex()`
- `puddle(t, g, o, teeth=True, wob=0.0, ex=lambda X, Y: 0 * X)`
- class `Puddle()`, methods show, pose

## salty

[`films/burger-crash/film/salty.py`](films/burger-crash/film/salty.py)

- `salty(m)`

## sets (dry-eye-eel)

[`films/dry-eye-eel/film/sets.py`](films/dry-eye-eel/film/sets.py)

- `tag(before)`
- `openbin(x, y)`
- class `Cone()`, methods at
- `bench(x, y, z=0.145)`
- class `Shop()`
- `shop()`
- class `Fall(skin, crust, n=90)`, methods at

## sets (gummy-hoard)

[`films/gummy-hoard/film/sets.py`](films/gummy-hoard/film/sets.py)

- `noisy(n, c1, c2, sc, rough=0.7, stretch=(1, 1, 1), bump=0.2)`
- `emis(n, c, e)`
- `mesh(n, v, f, m, smooth=False, uv=None)`
- `box(n, x0, x1, y0, y1, z0, z1, m, bev=0.006)`
- `lathe(n, pr, m, at=(0, 0, 0), k=36)`
- `ball(n, m, r=1, at=(0, 0, 0), k=24)`
- `pic(n, text, w, h, fg, bg, sub=None, size=0.5)`
- `sign(n, m, x, z, w, h, y, fr=None)`
- `lamp(p, t, e, sz, c, typ='AREA')`
- `fork(x, y, a)`
- `hoard_h(x, y)`
- `scene_on(k)`

## sets (burger-crash)

[`films/burger-crash/film/sets.py`](films/burger-crash/film/sets.py)

```
gummy back room and the abandoned burger kitchen. Both are centred on the origin, camera side is -y.
```

- `light(n, t, loc, dr, en, col, **k)`
- `track_new(fn)`
- `kitchen()`

## sets (goose-toothpaste)

[`films/goose-toothpaste/film/sets.py`](films/goose-toothpaste/film/sets.py)

- `noisy(n, c1, c2, sc, rough=0.7, stretch=(1, 1, 1), bump=0.2)`
- `emis(n, c, e)`
- `mesh(n, v, f, m, smooth=False, uv=None)`
- `box(n, x0, x1, y0, y1, z0, z1, m, bev=0.006)`
- `lathe(n, pr, m, at=(0, 0, 0), k=36)`
- `ball(n, m, r=1, at=(0, 0, 0), k=24)`
- `pic(n, text, w, h, fg, bg, sub=None, size=0.5)`
- `sign(n, m, x, z, w, h, y, fr=None)`
- `lamp(p, t, e, sz, c, typ='AREA')`
- `fork(x, y, a)`

## sets (one-seat)

[`films/one-seat/film/sets.py`](films/one-seat/film/sets.py)

- `noisy(n, c1, c2, sc, rough=0.7, stretch=(1, 1, 1), bump=0.2)`
- `emis(n, c, e)`
- `mesh(n, v, f, m, smooth=False, uv=None)`
- `box(n, x0, x1, y0, y1, z0, z1, m, bev=0.006)`
- `lathe(n, pr, m, at=(0, 0, 0), k=36)`
- `ball(n, m, r=1, at=(0, 0, 0), k=24)`
- `pic(n, text, w, h, fg, bg, sub=None, size=0.5)`
- `sign(n, m, x, z, w, h, y, fr=None)`
- `lamp(p, t, e, sz, c, typ='AREA')`

## sets (force-of-habit)

[`films/force-of-habit/film/sets.py`](films/force-of-habit/film/sets.py)

- `noisy(n, c1, c2, sc, rough=0.7, stretch=(1, 1, 1), bump=0.2)`
- `emis(n, c, e)`
- `mesh(n, v, f, m, smooth=False, uv=None)`
- `box(n, x0, x1, y0, y1, z0, z1, m, bev=0.006)`
- `lathe(n, pr, m, at=(0, 0, 0), k=36)`
- `ball(n, m, r=1, at=(0, 0, 0), k=24)`
- `pic(n, text, w, h, fg, bg, sub=None, size=0.5)`
- `sign(n, m, x, z, w, h, y, fr=None)`
- `lamp(p, t, e, sz, c, typ='AREA')`

## shop

[`films/sewer-man/film/shop.py`](films/sewer-man/film/shop.py)

- `font(sz, bold=True)`
- `box(name, x0, x1, y0, y1, z0, z1, m, bev=0)`
- `quad(name, p, m)`
- `tiletex(fn, c, g, nx, ny, sz=1024, var=5, off=False, checker=None)`
- `menu()`
- `noise_mat(name, c1, c2, scale, rough, bump=0.4, lo=0.4, hi=0.62, coat=0, sss=0)`
- class `Pizza(top='pepperoni', r=0.21)`
- class `Box(cb, lid)`, methods set
- `room()`
- `lights()`
- `cashier()`
- `BELT()`
- class `Gnome(i)`, methods put, rigid_, run, eat

## street

[`films/wanted/film/street.py`](films/wanted/film/street.py)

- class `MB()`, methods mi, box, poly, done
- `emtex(name, path, st)`
- `sign(name, w, h, draw, bg, px=900)`
- `wallsign(name, x, y0, y1, z0, z1, face, m)`
- `textures()`
- `building(name, face, x, y0, y1, h, wall, rng, floors, shop=True, awn=None, sil=None)`
- `merged(objs, name)`
- `mkcars()`
- `mktruck()`
- class `M()`
- `shopglass()`
- `build(full=True)`
- `lights()`

## town

[`films/force-of-habit/film/town.py`](films/force-of-habit/film/town.py)

```
Old town street along X. Jester walks along y=0 toward +X, facades on his left at y=1.05, more across the way at y=-5.2.
```

- class `Bk()`, methods add, box, emit
- `cobbles()`
- `flowers(B, x0, x1, y, z)`
- `window(B, M, x, z, w, h, lit=False, sh=0, shut=True)`
- `house(x0, w, side=1, seed=0, ground='door', front=True)`
- `sky(n=512)`
- `place(k)`

## world

[`films/in-my-way/film/world.py`](films/in-my-way/film/world.py)

```
Subway station, escalators, train and go-kart. Everything faces/travels along -Y; concourse floor z=0, platform floor z=-6.
```

- class `MB()`, methods mi, quad, box, prism, make
- `tube(name, pts, r, m, cyc=False, n=3)`
- `tiletex(name, c1, g, n=8, m=4, seed=0, rough=0.22, scale=1.0)`
- `signs()`
- `station()`
- `steps(off)`
- `onstep(k, q)`
- `train()`
- `doors(o)`
- class `Kart()`, methods at, show, rim
