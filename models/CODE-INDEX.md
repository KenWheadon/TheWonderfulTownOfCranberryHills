# Code index

Every reusable module, taken from the newest film that has it. Older films keep their own copy, so a film always renders with the code it was made with. When you start a new film, copy from the film named here. Shot lists, renderers and mixers are per film and not listed.

Made by reading the code; signatures are exact. `python models/tools/code_index.py` rebuilds it.

## about

[`films/i-dont-know/film/about.py`](films/i-dont-know/film/about.py) (in 5 films)

about.py : what the README and the script say about this film


## acting

[`films/living-records/film/acting.py`](films/living-records/film/acting.py) (in 7 films)

acting.py : short words for what people do in a shot. Places are metres; for hands: out to that side, forward, up, from the middle of the chest.

- `ev(v, t)`
- `looks(*k, w=0.9, d=0.22)`: [(second, place), ...]: looks there from then on
- `H(x, f, u, dir=(0, 0.3, -1), palm=(-1, 0, 0), grip=22, pole=(0.8, -0.2, -0.7), **k)`
- `frame_hands(a, t, spec)`
- `KH(*K, d=0.24, wob=0.008)`: hands that move from pose to pose: (second, {L:pose, R:pose}) or (second, pose for both). A pose may be a function of the time
- `ONB(*K, b0=0.0, **k)`: the same with beats of the song in place of seconds
- `seat(z=0.79, hip=0.93, fwd=0.34, up=0.3, chest=lambda t: (3, 0, 0), pelvis=(-4, 0, 0), y=0.0)`: sitting: z of the seat, height of this person's hips standing
- `P(x, y, yaw=0, z=0.0, **k)`: somebody standing there. seq=dance steps, in beats of the song
- `spit(t0, d=0.6, **k)`
- `spits(L, d=0.35)`: several, one after another
- `rear(L, d=0.5, b=3, k=1.0)`: what a big man's back does when the words come out: back, then forward
- `toss(R, t0, t1, p0, p1, h=0.5, seed=1, big=1.25, stay=None, until=None, spin=7.0, flat=(0, 0, 0), slow=None)`: one slice of pastrami from p0 to p1 (places, or functions of the time). stay: it lies there afterwards, turned by flat
- `blast(R, t0, to, n=20, who='y', dur=0.3, speed=5.5, spread=0.16, nuts=3, seed=2, dust=160, haze=4, big=1.1, **k)`
- `goat(R, at, yaw=0, z=0.0, bob=0.0, nod=0.0, turn=None, chew=(), jaw=1.0, letter='g', tilt=0.0, s=1.0, jawk=None)`: the goat in the tie. at, z, yaw, nod, turn: numbers or functions of the time; bob: how much of him keeps time; he sings what the shot's vo has under his letter
- `singer_mouth(o)`: after bar.jaw: no curtain between the lips: dark red inside, a tongue, and the bottom teeth, which are the only front teeth a goat has

## actor

[`films/dry-clean-only/film/actor.py`](films/dry-clean-only/film/actor.py) (in 69 films)

Puts a Person into a motion-capture performance, with reaching hands, a turning head and planted feet. a=Actor(person, clip='88_06', t0=.2, at=(0,0), yaw=180); a.solve(t) -> joint rotations G and positions P (rig space); a.bake(frames, fps) speed: number, or keys [[film second, clip second], ...] for slow motion and holds.

- `lerp_keys(k, t)`
- `blade_hand(O, B, E, grip=66, **k)`: right-hand target that holds a knife with its handle at O, blade along B, cutting edge towards E (world)
- class `Actor(person, clip_name, time=1.0, at=(0, 0), yaw=0, t0=0.0, anchor=None, **k)`, methods ct, world, solve, fax, thumb, palm, point, mouth, chest, grip, bake, face, show

## acts

[`films/business-is-good/film/acts.py`](films/business-is-good/film/acts.py) (in 1 films)

BUSINESS IS GOOD: the staging, one function per shot. Each builds who and what is in the shot and returns the camera.

- `bounce(t, p, h)`
- `man(R, lost=(), lose=None, tl=None, pos=None, yaw=90, mo=RUN, win=(-9, 99), tilt=None, only=None, frame=None, scale=1.0, who='p', floor=0.0, **k)`: pos(t): where his feet are; frame(t): instead, the matrix of the middle of his head (for a loose head). only: names of the regions that show
- `part(R, k, mo=STAND)`: one loose part of him, as an object with its cut end at the origin
- `who(R, w, at, yaw, p=0.0, walk=0.0, **k)`
- `case(R, w)`
- `purse(R)`
- `snail(R, at, yaw, loot='lamp', **k)`
- `money(R, t0, at, n=10, c=16, floor=0.0, up=1.4, seed=1, big=1.5, cone=None, speed=(1.5, 4.2))`
- `track(R, o, M, t0=-9, t1=99)`
- `hole(at, cover=True)`
- `S01(R)`
- `S02(R)`
- `S03(R)`
- `table(R, at, t0, cut=None, deckcut=True)`: the frogs' card game, seen from the street: dealer and swordsman behind the table
- `nocar()`
- `S04(R)`
- `S05(R)`
- `S06(R)`
- `S07(R)`
- `shade(R, at, r, name='shade')`
- `S08(R)`
- `safe()`: a bank safe, 1.2 m wide, on z=0, its door towards -Y; returns the body and the door (hinge on the left)
- `S09(R)`
- `S10(R)`
- `S11(R)`
- `S12(R)`
- `teeth(R, frame, scale, face=None, **k)`: what is left: the pointed teeth wearing the disco glasses
- `S13(R)`
- `S14(R)`

## ads2

[`films/first-national-bank/film/ads2.py`](films/first-national-bank/film/ads2.py) (in 3 films)

The three Volume 2 commercials: Gary's break room, Dot's laundromat, Brenda's bank counter, their props, and the book in each of them.

- `view()`
- `join(L, n)`
- `group(L, n)`
- `shrimp(d)`
- `dot(d)`
- `brenda(d)`
- `kids(e)`
- `book(M)`
- `bowtie()`
- `sock()`: a striped sock, 30 cm, hanging from the origin, toe to -Y
- `redspecs()`
- `keeper(n)`
- `snack(cozy=True)`
- `coatpanel()`: the front of a trench coat, standing where nobody should be: behind the ducks
- `gary(shot, A, fr, T, key, hide, THING)`
- `ducks(shot, A, fr, T, hide)`
- `snackbook()`
- `suds()`
- `hung(x, y, z, col, name, turn=0)`: a trench coat on a hanger
- `rail(gap=None)`
- `shirt()`: a white T-shirt held up by the shoulders, with a lot of pastrami on it. origin: middle of the collar, front to -Y
- `fluffy(i)`: a ten dollar note that came out of the dryer
- `opendryer(name='F0')`: one dryer stands open
- `sudsextras(shot, A, fr, T, key, hide, THING)`
- `sudsbook(fr=None)`
- `bank()`
- `silver()`
- `cloche(r=0.215, h=0.36)`
- `platter(at, r=0.255)`
- `garnish(at, r=0.22, seed=1)`
- `place_burger(at, sc=1.0, turn=0)`
- `pyramid(at, sc=1.05)`
- `stamp()`
- `pickle(seed=0)`
- `ledger()`: an open account book, 46 cm across, covers down
- `grill(at, w=0.62, d=0.4)`
- `flames(at, fr, T, w=0.54, d=0.32, n=26, big=1.0)`
- `bankextras(shot, A, fr, T, key, hide, THING)`
- `bankbook(fr, T)`
- `scene(set_, shot, fr, T)`
- `extras(set_, shot, A, fr, T, key, hide, THING)`
- `late(shot, A, fr, T, hide, gun)`: a detective nobody can see until t

## air

[`films/in-flight-meal/film/air.py`](films/in-flight-meal/film/air.py) (in 1 films)

The sky over Cranberry Hills: a sky with painted clouds, the town and the sea far below, a small airline and its one airliner, the cabin, a cockpit nose, an explosion, a big splash. Everything is made in code. Metres, Z up, people face -Y.

- `mesh(name, v, f, m=None, smooth=True, col=None)`
- `painted(name, rough=0.8, haze=0.0, **k)`: base colour from the Color attribute; haze: metres at which 63 percent is lost to the air
- `airy(m, haze, col=HAZE)`
- `sky(sun=(0.55, -0.45, 0.62), energy=5.2, warm=(1, 0.9, 0.74), strength=0.72, dusk=0.0)`: gradient sky, brighter near the horizon, haze below it
- `cloud_image(i)`
- `cloud(at, size, k=0, face=None, turn=0.0, a=1.0)`: a painted cloud, width `size` metres, that faces the point `face`
- `clouds(items, face)`
- `town(z=0.0, seed=2, R=1500, fine=0, hills=True, dens=1.0, haze=8000.0)`: streets, houses, a small downtown at the origin, trees, a beach at x of about 620 and the sea beyond it
- `sea(z=0.0, haze=8000.0, scale=0.05, x0=520, strength=0.55, deep=(0.01, 0.095, 0.17))`
- `text(s, size, m, ext=0.004)`
- `section(y)`: radius and height of the fuselage's middle at y metres from the nose
- `airliner(glass=True)`
- `cabin(rows=4, extra=())`: a stretch of cabin: aisle along Y at x=0, seats face -Y, camera ahead of them looking +Y
- `seatobj(at, seat=None, head=None, arm=None, yaw=0.0)`
- `trolley()`: the drinks trolley: 30 cm wide, faces -Y, stands on z=0
- `fire_mat(i)`
- `boom(at, t0, fr, T, size=10.0, n=15, seed=1, slow=1.0, cool=1.0)`: a fireball that rolls up into dark smoke, and pieces of airliner
- `debris(at, t0, fr, T, n=40, speed=16.0, seed=3, fall=6.0, size=1.0, rise=0.0)`
- `splash(at, t0, fr, T, size=12.0, n=460, seed=2, slow=0.75)`: a crown of water: many drops, foam in the middle, a ring that runs out
- `puff_mat(i, col, emit=0.55)`
- `lump()`
- `ball(col, emit=0.55)`
- `setball(o, g, f, at, r, gone, on=True, top=1.4)`
- `poof(at, t0, fr, T, size=1.0, seed=0, slow=1.0, n=11)`: a burst of magic smoke

## animals

[`films/living-records/film/animals.py`](films/living-records/film/animals.py) (in 14 films)

Animals as single meshes with painted colours, facing -Y, standing on the floor. animal(name) -> object

- `build(n)`
- `animal(n)`
- `coat(n)`
- `seal(L=1.55)`
- `soldier(n, hat=True)`: an animal still wearing its helmet, with shape keys: turn (head to its left), nod (head up)

## animatic

[`films/one-bomb/film/animatic.py`](films/one-bomb/film/animatic.py) (in 2 films)

animatic.py SOUND.wav OUT.mp4 : the board pictures, each held for as long as its shot lasts, with the rough sound


## bank

[`films/dry-clean-only/film/bank.py`](films/dry-clean-only/film/bank.py) (in 47 films)

First National Bank: the street front, the marble hall, the teller's window, and the giant burger ticker.

- `flat(x0, y0, x1, y1, z, m, name='flat')`
- `street()`
- `noskate(at, turn=0)`: a low folding board: NO SKATEBOARDING
- `daylight(res, spp)`
- `marble(name, a, b, scale=1.2, rough=0.12, tile=None, tb=None)`
- `vault(at)`
- `hall(screen=True)`
- `door(open_)`: two brass-framed glass leaves; returns function(frame, amount)
- `hall_light(k=1.0)`
- `fnt(s, w='ExtraBold')`
- `price(c)`
- `ticker(c)`: a picture of the board
- `show(c)`

## bar

[`films/living-records/film/bar.py`](films/living-records/film/bar.py) (in 8 films)

Hold the Pastrami: the sushi bar as it looks tonight, pastrami sushi, the salmon, the goat who drove here.

- `words(s, at, size, m, font='Bold', yaw=180)`
- `room(board=True)`
- `pnigiri()`: rice under a slice of pastrami; one shared mesh each, so a hundred cost nothing
- `piece(kind)`
- `tray(w=0.34, d=0.17)`
- `served(kind, n=2, k=1.7, w=0.34, seed=0)`: a tray with pieces on it
- `pyramid(kind, at, n, k=1.7, seed=1)`
- `boat(at, yaw=0, k=1.0, cargo=26)`: a wooden boat, the way a party orders it
- `fish_mesh()`
- `fish_mats()`
- `salmon()`: shapes: 'flap' bends it to its left, 'wrap' lays it round a face (belly side), 'droop' lets both ends hang
- `car_keys()`
- `jaw(o)`: a mouth for a goat with something to say: everything under a line along the muzzle swings down
- `goat(keys=False)`: glasses, a tie, and somewhere to be
- `tie(parent)`
- `goat_car()`: he drives past the open door with his head out of the roof

## base

[`films/dry-clean-only/film/base.py`](films/dry-clean-only/film/base.py) (in 63 films)

Shared helpers: materials, boxes, imports, skinned creatures.

- `link(o)`
- `empty(n='e', at=(0, 0, 0), turn=0)`
- `sm(x)`
- `mat(name, col=(0.8, 0.8, 0.8), rough=0.5, metal=0.0, emit=0, **k)`
- `texmat(name, folder, size, tint=(1, 1, 1), bump=1.0, rough=None, stain=(0.78, 1.1), rot=(0, 0, 0), coord='Position', scale3=None, sat=1.0)`: photographic material projected from three sides, in metres
- `boxes(items, mats, name='boxes', bevel=0, parent=None)`: many boxes in one mesh; items=(lo,hi,material index)
- `box(lo, hi, m, name='box', bevel=0, parent=None)`
- `mesh(name, v, f, m=None, smooth=True, parent=None)`
- `lathe(prof, m, n=32, name='lathe', parent=None, cap=True)`: prof = [(radius,z),...] spun round Z
- `tube(pts, r, m, n=10, name='tube', parent=None)`: r a number or list; round tube through points
- `asset(n, part=None)`: mesh objects of a Poly Haven model, loaded once per scene and hidden
- `reset()`
- `put(n, at, turn=0, scale=1, part=None, parent=None, tilt=(0, 0), centre=False, sx=None)`: linked copy of an asset (or one part of it, centred on its own origin)
- `scatter(name, objs, pts, parent=None)`: pts=[(at,turn deg,scale,index)]; instanced through one shared mesh each
- `joined(objs, name='j')`: one mesh out of several (world space)
- class `Skinned(name, V, F, B, W, nb, col=None, mats=None, mi=None)`, methods key: A mesh moved by free rigid bones. key(frame, {bone:4x4}) sets where each bone has gone from rest.
- `stage(res=(960, 540), spp=24, hdri=None, strength=1.0, sun=None, rot=0, clamp=6, grade=None)`
- `camera(at, look, lens=40, fstop=None, focus=None)`
- `shoot(path)`
- `fresh()`

## beats

[`films/living-records/film/beats.py`](films/living-records/film/beats.py) (in 10 films)

beats.py : the clock of Living Records. 13 pictures a beat, about 111 beats a minute, swung. The band starts 6 beats (78 pictures) into the film.


## bike

[`films/dry-clean-only/film/bike.py`](films/dry-clean-only/film/bike.py) (in 37 films)

The tandem: modelled in metres, front towards -Y, wheels on z=0. key(frame, matrix, metres rolled, crank angle).

- `pedal(i, side, a)`: pedal axle in bike space; i=0 front, 1 rear; side +1 = rider's left
- `arc(c, r, a0, a1, n, x=0)`
- class `Tandem()`, methods key

## birds

[`films/in-flight-meal/film/birds.py`](films/in-flight-meal/film/birds.py) (in 1 films)

The birds that cannot fly, and what they become. Sculpted in code: smooth blobs, turned into a mesh, with painted colours. Hen, Penguin, Ostrich, Whale. All face -Y. pose(f, M, ...) sets a key for frame f. Ducks and the gull are in ducks.py and gull.py.

- `sculpt(name, parts, h, k=0.05, smooth=True)`: parts=[('e',centre,radii,colour) | ('c',a,b,ra,rb,colour)], h: grid step, k: how softly they melt together
- `plumage(name, rough=0.8, scale=60.0, bump=0.5, dist=0.012, sheen=0.25)`
- `recolour(o, fn)`
- `eye(at, r, n, parent, iris=(0.85, 0.45, 0.06), white=None, lid=(0.8, 0.5, 0.4), pup=0.5)`: an eye that looks along n, with a lid that closes: returns the lid's pivot
- class `Bird()`, methods base, pivot, put, pose, at
- `gingham(q, attr=None)`: red and white check, squares of q metres
- `bib(w, h, z, front, n=14, k=16, name='bib', wave=0.02)`: a napkin: w wide, h long, hanging from z; front(x,z) gives the y of the chest
- `ell(c, r)`
- class `Hen(size=1.0)`: the man who ordered the chicken. .62 m tall at size 1
- class `Penguin(size=1.0)`: the man who slept through it: sleep mask, neck pillow, .95 m
- `sleepmask(c, rx, ry, h, m=None, n=48)`
- `neckpillow(c, R, r, col=(0.08, 0.42, 0.46))`
- `scarf(c, rx, ry, r, m)`
- `pillbox(c, r, h, m, g, tilt=(0, 0, 0))`: the cabin crew's little hat
- class `Ostrich(size=1.0)`, methods run: the flight attendant: hat, scarf, 2.0 m. Her legs run whether there is ground or not
- class `Whale(size=1.0, wet=True, who='three')`, methods prof, three_wear, on, wrap, sushi_wear, swim, cups: 22 m of humpback, nose at y=-11. It keeps what people were wearing: who='three' the napkin, the sleep mask and the little red hat; who='sushi' Sushi Man's hair and topknot, headband, beard, eyebrows and apron.

## blaze

[`films/one-bomb/film/blaze.py`](films/one-bomb/film/blaze.py) (in 4 films)

Fire, smoke and water out of camera-facing cards. B=Blaze(sc,cam); add emitters (functions of the time that return cards); B.tick(t) refills the meshes. A card: (centre bottom or middle, width, height, cell 0..63, strength, alpha, roll, up-vector or None). All paths are in metres, all times in seconds of the shot.

- `link(o)`
- `material(k)`
- `nz(*a)`
- `ease(x)`
- class `Blaze()`, methods add, light, tick
- `body(a, k, size=1.0, seed=0, bones=None, B=None)`: somebody on fire. k(t) 0..1
- `flames(L, k, seed=0, kd=None)`: L=[(place,width,height)] ; steady big flames, k(t) 0..1 how far it has caught
- `column(p, k, rate=5, life=4.0, size=(0.8, 3.4), rise=1.7, wind=(0.5, 0.1), seed=0, kind='smoke', alpha=0.7, st=1.0, spread=0.5)`: smoke or steam going up; already there when the shot opens if k(t<0)>0
- `jet(src, on, kind='fire', L=2.6, seed=0, rate=46, life=0.55, w=0.8)`: src(t)->(nozzle point, direction); on=[(t0,t1)]; L how far it gets
- `splash(p, on, n=26, size=1.0, seed=0, kind='spray', back=None)`: water hitting something: p(t) where; back = direction it bounces to
- `fwoomp(p, t0, size=1.5, n=16, seed=0, up=1.2)`: the soft explosion with which something catches fire
- `embers(lo, hi, k, n=40, seed=0)`
- `keyed(sock, fn, fr, T)`
- `soot(h, fn, fr, T, seed=0.0, skip=('eyes', 'teeth', 'tongue'))`: black patches all over somebody; fn(t) 0..1
- `char(zones, fr, T, names=('Brick', 'Brick2', 'Trim', 'WinF', 'ShopG', 'Con', 'Walk', 'AwR', 'AwW', 'AwG', 'Bd', 'CrateW', 'IceB'))`: burnt fronts. zones=[(x0,x1,fn(t) 0..1)]
- `wet(h, fn, fr, T, skip=('eyes', 'teeth', 'tongue'))`: darker and shiny; fn(t) 0..1

## boardtext

[`films/first-national-bank/film/boardtext.py`](films/first-national-bank/film/boardtext.py) (in 3 films)


## bombman

[`films/one-bomb/film/bombman.py`](films/one-bomb/film/bombman.py) (in 1 films)

ONE BOMB: the man, the giant bomb, the BOMBS shop, the building with a face.

- `man()`: a demolition man at the end of his stock: orange overalls, goggles on the forehead, singed hair standing straight up
- `bomb()`: origin in the middle, fuse on top, LAST ONE on both sides. Returns the empty; the fuse ends at TIP
- `small(at, r=0.16, name='sb')`
- `shop(x0=4.2, x1=9.6, wreck=False, closed=None)`: BOMBS. A counter in front, pyramids of bombs, a price board, an OPEN sign. wreck: only the door frame and the sign are left
- `flip(at)`: a small board: OPEN on one side, CLOSED on the other; turn it about Z
- class `Face(x0=-8.4, x1=-2.0)`, methods set: the fire extinguisher shop wakes up: windows are eyes, the shutter is the mouth. set(open 0..1, look point, brow)
- `bag()`: a small paper bag, held at the top
- `rubble(x0=-2.0, x1=15.4, door=None)`: what is left of three shops

## bowl

[`films/the-bowl/bowl/bowl.py`](films/the-bowl/bowl/bowl.py) (in 1 films)

The stunt bowl: a wooden wall-of-death bowl with a flat floor, a curved transition and an 80 degree wall. surf(th, s, h): matrix of something that rides the wall. s = metres up the surface from the middle; its front (-Y) points along +th, its up (+Z) is the wall's inward normal.

- `prof(s)`: radius, height, slope
- `surf(th, s, h=0.0, d=1, yaw=0.0)`
- `jag(i)`
- `in_hole(th, s, i, H)`
- `wall(hole=None)`
- `banner_png()`
- `ring(r0, z0, r1, z1, m, n=192, name='ring', uv=False)`
- `sky(sc, stars=True, moon=None)`: dusk: deep blue overhead, a warm band low down, stars; light comes mostly from the lamps
- `light(kind, name, at, to, en, col, size=1.0, cam=False)`
- `arena(hole=None, crowd=True, strings=True, power=1.0)`
- `stage(sc, res, spp)`
- `outside(hole=None, lights=True)`: the fairground at night: dark grass, the bowl's striped outer wall, small tents and strings of lamps
- `patch(fr, t0, fps=24, H=HOLE, seed=5)`: the boards that fill the hole, until t0

## bs

[`films/bear-trap/film/bs.py`](films/bear-trap/film/bs.py) (in 6 films)

bs.py AD OUT.jpg [ids]: contact sheet of the stills with their words on


## busstop

[`films/i-dont-know/film/busstop.py`](films/i-dont-know/film/busstop.py) (in 1 films)

place.py : the street of The Shrimp Dance, by day, all made in code. stop() is the wide pavement with the bus stop; street(names) any other stretch. The pole has two signs: BUS, and one that says NO LOITERING, which has a poster taped over it. Boombox, bench, open manhole.

- `picture(name, w, h, draw)`
- `fit(d, s, w, big=400, wt='ExtraBold')`
- `sign_art(im, d)`
- `shrimp_art(d, cx, cy, R, col, dark)`: a curled shrimp, drawn by a detective
- `poster_art(im, d)`
- `imat(name, p, rough=0.6, **k)`
- `board(name, w, h, m, nx=1, nz=1)`: a flat picture, middle at the origin, facing -Y
- `pole()`
- class `Poster()`, methods set: the dance poster. Taped over the sign; swing(t) lets the top go, fall(t) seconds since it let go altogether
- `bench()`
- class `Boombox()`, methods tick: an enormous one. Origin under its middle, faces -Y, .84 wide
- `manhole(at, lid=None)`: an open manhole and its lid beside it
- `sky(res, spp)`
- `street(res, spp, names, ys=4.9, x=(-14, 14), near=False, mid=0.0, seed=2, props=True)`
- `stop(res, spp, near=False, hole=True)`

## cast

[`films/dry-clean-only/film/cast.py`](films/dry-clean-only/film/cast.py) (in 71 films)

The gamer and the kicker. MakeHuman CC0 data, faces that can talk.

- class `Talker()`
- `eyes(h)`
- `finish(s)`
- `gamer()`
- `under_collar(s)`
- `kicker()`
- `face(h, a, fr, vo, who, gain=1.15, fps=24)`

## cast2

[`films/one-bomb/film/cast2.py`](films/one-bomb/film/cast2.py) (in 17 films)

The mark: a cheerful tourist. And a stand-in for the detective until the real one is in the building.

- `mark()`

## cast3

[`films/not-beans/film/cast3.py`](films/not-beans/film/cast3.py) (in 1 films)

cast3.py : the two people of Not Beans who are not zebras. Barb, who runs checkout 1, and the Bean Can Woman, who has seen no beans.

- `barb()`
- `badge(h)`: BARB, in white on black, on her chest
- `beanlabel(im, d)`
- `beanmat(i=0)`
- `bean_mesh(i)`
- `beans(P, parent=None, seed=1)`
- `beancan()`: the lower half of her: a can of beans, 84 cm high, open at the top
- `beanlady()`: her upper half. Everything of her below the hips is inside the can
- `showercap(h)`: her yellow shower cap, in head rest space
- `scangun()`: the scanner she holds. Origin in the hand, beam along -Y
- `pricegun()`

## cast_air

[`films/in-flight-meal/film/cast_air.py`](films/in-flight-meal/film/cast_air.py) (in 1 films)

Who is on board. s Sushi Man, a the flight attendant, b the businessman from the diner, c the captain, t the trucker who sleeps, g the gym guy, f the foodie, m Nana. n is Granny, at home on her balcony.

- `chef()`
- `soot(h, k=0.8)`: he has been too close to an airliner
- `business()`
- `trucker()`
- `captain()`
- `attendant()`

## cat

[`films/off-the-table/film/cat.py`](films/off-the-table/film/cat.py) (in 3 films)

BUSINESS MEH: a giant hairless cat on his back legs, in a suit that is too small. meh() -> person Head space: origin at the bottom of the neck, -Y forward, Z up. h.P_(p) puts a head-space point into the rig's rest space.

- `mline(x, y)`
- `build()`
- `skin()`
- `eye_mat()`
- `crust_mat()`
- `crumb(r, seed=0, sq=0.7)`: a lump of what collects in the corner of his eye
- `ear(sx)`: a satellite dish of an ear
- `at_(ob, n, x)`
- `pinstripe(s, name, meta)`
- `meh()`

## character

[`films/dry-clean-only/film/character.py`](films/dry-clean-only/film/character.py) (in 75 films)

Builds a rigged, clothed human in Blender from CC0 MakeHuman data. Reads data files only.

- `read_pack(path)`
- `read_target(path, n)`
- `to_blender(p)`
- `img(path, data=False)`
- class `Human(cfg, data, mp)`, methods skin, eye, surface

## chefkit

[`films/a-regular-day/film/chefkit.py`](films/a-regular-day/film/chefkit.py) (in 1 films)

The cast: the sushi master and the SEALs. Built on character.Human (CC0 MakeHuman data).

- `link(o)`
- `mat(name, col=(0.8, 0.8, 0.8), rough=0.5, metal=0.0, emit=0, **k)`
- `shape(eth, old=0.0, muscle='average', weight='average', ideal=0.5)`
- class `Person(cfg)`, methods garment, layer, skinned, rigid, at: like Human, but wears several garments: outfits=[(name, material function or None, keep(rest positions)->mask or None)]
- `mouth_point(s)`
- `attr(t, name='rest')`
- `cloth(colour, grey='_dye', rough=0.85, camo=None, normal=1.0, sheen=0.2, weave=None)`: garment material: the garment's own folds and seams, in a new colour (or camouflage)
- `fabric(name, col, rough=0.85, scale=500, bump=0.3)`
- `ring(at, R, h, m, tilt=0, n=40, name='ring', sx=1.0, sy=1.0)`: a cloth band: closed loop, radius function R(angle)
- `prim(kind, at, size, m, rot=(0, 0, 0), bevel=0.004, seg=24, name='p')`
- `skull(s)`: measured head: centre, half-width, front, back, top, brow height (rest space)
- `band_radius(sk, z, h, pad)`
- `chef(faces=None)`
- `tan_skin(s, c)`
- `beard(s, sk)`: a short beard: a few thousand real hairs on the chin, jaw and lip, moving with the face
- `apron(s, m)`
- `seal(k=0, detail=True)`
- `helmet(s, sk, shell, dark, glass, web)`
- `helmet_prop()`
- `vest(s, tan, web, dark)`

## chips

[`films/the-bowl/bowl/chips.py`](films/the-bowl/bowl/chips.py) (in 1 films)

Far too many tortilla chips: a jet that flies, bounces and slides in the bowl, and a rising sea of them.

- `chip_mat()`
- `chip_mesh(seed=0, size=0.17)`: a rounded triangle, curled like a real one
- `variants(size=0.17)`
- `scatter(name, P, rot, sc, spin=None, size=0.17)`: points P carry chips; rot = euler, spin = euler per second
- `keys(o, fr, fn)`
- `rad(z)`: radius of the bowl at height z
- `sea(fr, level, fps=24, n=26000, seed=2, rmax=None, size=0.17)`: level(t) -> height. The surface heaves a little
- `jet(fr, emit, n, fps=24, t0=0.0, t1=9.0, level=lambda t: -9, seed=1, spread=1.6, size=0.17, sc=(0.8, 1.3), pre=0.0, collide=True, g=-9.8, drag=0.35, box=(0.1, 0.1, 0.1))`: emit(t) -> (origin, velocity) in the world; n chips leave between t0 and t1

## clearer

[`films/hold-the-pastrami/film/clearer.py`](films/hold-the-pastrami/film/clearer.py) (in 1 films)

clearer.py: a little more P in pastrami, and a breath before it, so a phone can say it

- `load(p)`
- `g(a, K)`
- `save(n, a)`

## concert

[`films/finger-food/film/concert.py`](films/finger-food/film/concert.py) (in 1 films)

The past: a concert grand on a dark stage, and the sunny street where he once waved.

- `stage(res, spp)`
- `piano()`
- `past(res, spp)`
- `handprint(at)`: sauce on a wall that faces -Y: a palm, five long boneless fingers, drips

## court

[`films/dry-clean-only/film/court.py`](films/dry-clean-only/film/court.py) (in 35 films)

Rug Court: walnut panels, a high bench, a witness stand, twelve rolled-up rugs in the jury box, exhibits that can be eaten, and a lamp.

- `wood(name, col, rough=0.34)`
- `bx(lo, hi, m, b=0.008)`
- `merge(L, name)`
- `panels(plane, a0, a1, z0, z1, n, m, at, face)`: raised frames along a wall. plane 'x' (wall runs along x at y=at, facing face) or 'y'
- `room()`
- `bench()`
- `gavel()`
- `chair(at, turn, seat=None, z=0)`
- `tables()`
- `gallery()`
- `carpet_mat()`
- `sheet(P, m, name='sheet', thick=0.012)`: grid of points (nu,nv,3)
- `carpet(y0=-5.1, y1=3.1)`
- `moth_shape(x, z, s=1.0)`: inside his outline? x,z from the middle of the chest, metres
- `eaten_mat(k)`
- `hangrug(top, w, h, k, rod=False, bites=None, shape=None)`: top: middle of the upper edge. bites: [(x,z,r,t)] from the top middle, z down negative; shape: a hole that has always been there
- `rack(k=None, letter='A', bites=None, shape=None, stub=False)`: brass stand with an exhibit on it
- `bite_time(L, fr, T)`
- `stand(mt=True)`
- `coir()`
- `doormat(at, w=0.8, h=0.7)`: sitting up straight in the witness chair, slightly nervous
- `roll(k, h=0.92, seed=0)`: a rolled rug, spiral and all
- `jury(full=True, gone=(), tags=False)`
- `cone(at, turn=0.0, s=1.0)`
- `cones()`
- `scraps(pts, n=26, seed=3, cols=((0.4, 0.05, 0.06), (0.05, 0.22, 0.24), (0.62, 0.52, 0.35), (0.2, 0.06, 0.18)), spread=0.12)`: tufts of wool left behind
- `lamp()`
- `light()`
- `build(shot)`

## crab

[`films/dry-clean-only/film/crab.py`](films/dry-clean-only/film/crab.py) (in 4 films)

Tracksuit crab, shared by the crab family film and the Dry Eye Eel adventure. Needs bpy and numpy only. from crab import Crab c = Crab('dad') # cobalt tracksuit, orange-brown shell (the film star) c.pose(x, y, yaw=0, s=1.4, ...) # once per frame, nothing depends on the frame number c.show(False) Faces -Y at yaw 0. s=1 is about 1.05 m to the top of the shell (eyes a bit higher), so s=2.7 is about 3 m. pose() arguments z height, yaw/pitch/roll degrees (pitch>0 leans forward), crouch 0..1 dist metres walked (drives the legs), wdir local walking direction, default sideways (1,0) l, r claws ('l' is his left, +X at yaw 0): dict(p=world point to grip, d=world finger direction, open=0..1, roll=deg) or dict(q=point in crab units relative to him, ...) ; None rests mouth 0..1 talking range is about 0..0.45, 1 is wide enough to swallow someone (about .52*s wide, .46*s tall) gaze (yaw, pitch) degrees, look (x,y,z) world point overrides it ; lid 0 open .. 1 shut, default .5 deadpan ; brow -1 sad .. 1 angry chew phase in radians or None ; t seconds for idle motion ; warp function(world verts)->world verts applied last voice for his line: kokoro v1.0 "bm_lewis", lang en-gb, then 2.5 semitones down by resampling (create at speed .92*2**(2.5/12)=1.063, play back at 2**(-2.5/12)). c.mouth_world() gives the centre of the open mouth, c.grip('r') the point between the claw fingers.

- `ss(a, b, t)`
- `rot(ax, d)`
- `nrm(v)`
- `vnoise(p, f, seed=0)`
- `tube_faces(n, k, cap=True, b=0)`
- `tube(P, R, k, up=(0, 0, 1), R2=None)`: rings of k points round path P; R in the side direction, R2 along 'up'
- `bez(p, n)`
- `mat_shell(name, sat=1)`
- `mat_cloth(name, img)`
- `mat_plain(name, c, rough=0.4, coat=0, metal=0, sss=0)`
- `img_from(name, a)`: a: HxWx3 linear-ish display colours 0..1, row 0 at the bottom
- class `Crab(name='crab', shell=(0.62, 0.17, 0.045), belly=(0.8, 0.52, 0.3), suit=COBALT, stripe=(0.9, 0.9, 0.88), stache=1.0, big='r', back=None, spines=True, eye=(0.62, 0.36, 0.05))`, methods surf, add, base, lid_faces, claw_topo, claw, md, pose, make, objs, show, mouth_world, body_pt, mat, grip

## crew

[`films/one-bomb/film/crew.py`](films/one-bomb/film/crew.py) (in 5 films)

The crew. c the Chief, b Brenda, r Kevin; k the baker, o the office man, i the ice shop owner, n Nana. MAKE[letter]() Everybody of the crew has a FIRE tank and a WATER tank on the back, a flame nozzle in the right hand and a water nozzle in the left.

- `turnout(col)`: heavy coat and trousers with reflective bands. The bands are a distance written on every point
- `helmet(h, col, name, shield=(0.8, 0.6, 0.1), big=1.0)`: the old leather kind: ribs, a wide brim that is long at the back, a shield on the front
- `pack(h)`: two tanks on the back. FIRE and WATER
- `fighter(eth, old, weight, skin, hair, col, hat, name, eyes='eyes_brown.png', brow='eyebrows_eyebrow003', extra={}, base_={}, fem=False, muscle='average', **k)`
- `bigtache(h, col=(0.075, 0.03, 0.012))`: a huge handlebar moustache; h.tips: where it burns
- `chief()`
- `brenda()`
- `kevin()`
- `apron(h, g, m)`
- `baker()`
- `iceman()`
- `nozzle(fire)`
- class `Hose(fire, n=26, k=10, r=0.013)`, methods set: from the tank to the nozzle; a mesh whose points are set for every picture
- `arms(d)`: what the two hands do. d['fire'], d['water']: dict(aim=point or fn(t), up=keys 0 (hanging) .. 1 (raised and aiming)). Right hand fire, left hand water

## crowd

[`films/dry-clean-only/film/crowd.py`](films/dry-clean-only/film/crowd.py) (in 62 films)

The other four: Dot behind the counter, Nelson and his whites, Kaylee, and the granny with the rye bread.

- `finish(h)`
- `specs(h, m, r=0.021, w=0.0016, sq=1.0)`
- `tint(h, col, part='body')`
- `dot()`
- `nelson()`
- `kaylee()`
- `granny()`

## cust

[`films/dry-clean-only/film/cust.py`](films/dry-clean-only/film/cust.py) (in 25 films)

The hungry. b the businessman, f the foodie, t the trucker, n Nana.

- `napkin(h, g)`: a white napkin tucked into the collar
- `business()`
- `trucker()`
- `trucker_cap(h, a=(0.05, 0.16, 0.07), b=(0.72, 0.7, 0.62))`: foam front, mesh back, bill
- `tache(h, col=(0.1, 0.045, 0.02))`
- `trucker()`
- `phone()`
- `tan(k)`: hold bright skin back under the daylight from the windows

## cuts

[`films/off-the-table/film/cuts.py`](films/off-the-table/film/cuts.py) (in 1 films)

cuts.py : lines cut out of older recordings, or put together from two of them. Nothing here is a new recording.

- `fade(a, i=0.006, o=0.02)`
- `cut(n, a, b)`
- `join(a, b, x=0.014)`
- `save(n, a, words)`

## cyclops

[`films/dry-clean-only/film/cyclops.py`](films/dry-clean-only/film/cyclops.py) (in 59 films)

The Cyclops: one big clouded eye in the middle of the face, real lids that slide over it, a single brow, curls, a Greek tunic. 2.2 m tall.

- `sculpt(s)`
- class `Cyc()`
- `eye_mat()`
- `keyed(h, name, P0, F, shapes, m, uvs=None, **at)`: a mesh with shapes, fixed to the head
- `eyeball(h)`
- `lids(h, skin)`
- `fold(h, m)`: a soft roll of skin round the opening, hides where the face ends
- `lash_and_brow(h)`
- `skin(h)`: paints the old eyes out of the skin picture
- `curls(h)`
- `tunic(s, name, meta)`: cream wool with a blue Greek key band at the hem
- `key_image()`
- `cyclops()`
- `corner(h)`
- `mouth_y(h, z)`
- `sandals(h)`: flip-flops: it is laundry day
- `lid_weights(kind, a)`

## dance

[`films/living-records/film/dance.py`](films/living-records/film/dance.py) (in 8 films)

dance.py : the four steps of the Shrimp Dance for any Actor, on the beat. They are arrest orders: Hands up. Get down. Little legs. Step back. D=routine([(beat,'up'),(beat,'down'),...], b0=beat of the shot's second 0, ph=beats late, k=how big) -> dict(dance=..., hands=..., root=...) for an Actor. Steps: idle nod groove sway up down legs back freeze. A step holds until the next one. 'back' hops backwards twice and stays there; 'home' comes forward again while grooving.

- `tri(x)`
- `idle(b)`
- `nod(b)`
- `sway(b)`
- `groove(b)`
- `up(b)`
- `down(b)`
- `legs(b)`
- `back(b)`
- `freeze(b)`
- `pose(t, a, f, frame='body')`
- `a_swing(b)`
- `a_up(b)`
- `a_down(b)`
- `a_legs(b)`
- `a_hang(b)`
- `blend(x, y, u)`
- `routine(seq, b0=0.0, ph=0.0, k=1.0, blend_=0.42, arms=None, start=0.0)`: seq in the same beats as b0

## dco

[`films/dry-clean-only/film/dco.py`](films/dry-clean-only/film/dco.py) (in 1 films)

DRY CLEAN ONLY: customers at Tracksuit Suits. The shop, the crab and the eel are trk.py's. This adds the customers (Pig Man muddy, washed, pressed and in a tracksuit; Cheeto Clown; Granny), the sign, the dry cleaner's rail under the ceiling, and the props. MAKE[letter](d) builds a person for film.py: p Pig Man, k Cheeto Clown, g Granny. place() is the shop with our things in it, extras() plays everything that moves.

- `over(m, col, fac, rough=None, coat=None)`: fac(N,L,tree)->socket 0..1
- `splat(level, soft=0.05, scale=9, drops=True)`: mud: solid below a height of the resting body, splashes above it
- `dust(h, keys)`: orange finger marks that grow together. Returns the node whose value is the amount, 0..1
- `trackify(h, c, ease=0.006)`: a tracksuit on a person who has the two pieces
- `pig(d)`
- `clown(d)`: Cheeto Clown, his own head, hands and shoes, in a white tracksuit that does not stay white
- `sk(h)`
- `K_mouth(h)`
- `sign()`: on the back wall, over the jars
- `track(W)`: the rail the dry cleaner's sends things over on
- `tag(txt='$19', w=0.15, h=0.095, c=(0.92, 0.9, 0.84))`: a card on a string. Its eyelet is the origin, it faces -Y and hangs down
- `twenty()`: a folded note. Flat in XZ, faces -Y
- `cheeto(seed=0, L=0.06)`
- `snackbag()`: a bag of Cheetos, upright, open at the top. No lettering but CRONCH
- `plastic()`
- `garment_bag(H, w=0.44, d=0.27, top=0.3, seed=1)`: thin plastic over a hanging person. Origin at the neck; goes up by top, where it is gathered round the hook, and down by H
- `longhanger(H, at=(0,), r=0.028, w=0.0055, turn=0.0)`: the hanger in somebody's shoulders. Origin at the back of the neck, the hook H above it; at: one hook for each x, for a head that would hide the middle one
- `place(shot, fr, T, key, hide, THING, TICK)`
- `neck(a, t)`: the back of the neck of an Actor: 4x4
- class `Hold(o, f, t0=None, t1=None)`, methods tick: something that is where a function of the second says, also when that depends on the crab or the eel
- `heldsuit(c)`
- `drop(r=0.011)`
- `puddle(r=0.3, seed=1)`
- `prints(L)`: muddy footprints: (x,y,yaw degrees)
- `extras(shot, A, fr, T, key, hide, THING, TICK)`

## deal

[`films/off-the-table/film/deal.py`](films/off-the-table/film/deal.py) (in 1 films)

OFF THE TABLE: everything that ends up on the table, and then off it. The table's sign, the gold pen, the case of money, the zebra's ticket, the clipboard, and the loose parts of Gold Suit Man: Limb (an arm or a leg that can move by itself), Whole (his body or his head, put anywhere).

- `root(n)`
- `into(e, L)`
- `table(M)`
- `sign()`: a little card in a brass foot: THIS TABLE FOR SALE; the same on both sides
- `pen()`: a fat gold fountain pen lying along X
- `wad(k=0)`
- `case()`: a gold briefcase full of money, open; the hinge is at +X, so it faces -X
- `ticket(n='2')`
- `clipboard()`: held flat: the paper looks up +Z, the top edge is at +Y
- `biro()`
- `keep(k)`: only one part of him: 'armL', 'armR', 'legL', 'legR', 'body' (no arms, legs or head) or 'head'
- class `Loose(h, **k)`
- class `Limb(k, fn)`, methods solve, world: an arm or a leg. fn(t) -> dict(w=wrist or ankle, d1=, d2= directions of the upper and lower half, hd= direction of the hand or foot, pn= which way the palm (or the toes' top) looks, curl=[(a,b,c) for index, middle, ring, pinky], thumb=degrees)
- class `Whole(h, M, head=False)`, methods world: a bust, a torso or a head, put anywhere. M(t): the world matrix of its foot point (where the legs were) or, for the head, of the middle of the head

## deli

[`films/a-regular-guy/film/deli.py`](films/a-regular-guy/film/deli.py) (in 38 films)

Pastrami and nutmeg. Slices fly, slap onto faces and stay there, bent to the face; nutmeg comes whole and as dust.

- `meat_mat()`
- `outline(seed)`
- `grid(seed, nr=9, na=36)`
- `mesh(name, P, F, Q, thick=0.003)`
- `thicken(o, t=0.0032)`
- `slice_mesh(seed)`
- `slice_obj(seed)`
- `face_bvh(h)`
- `draped(h, x, z, ang, seed, slide=0.0, off=0.0045)`: a slice hanging on a face at (x,z), turned by ang; shape 'slip' hangs lower. Returns object (fixed to the head), middle point, normal
- `nut()`
- `haze_mat(i)`
- `key(o, f, *ps)`
- `burst(fr, T, t0, src, aim, n=24, dur=0.45, speed=5.5, spread=0.1, slow=1.0, seed=1, stick=None, floor=0.004, nuts=5, dust=220, haze=5, dust_on=None, through=1.0, big=1.0, stop=None, vanish=False)`: src(t),aim(t): world points. stick: [(person actor, [(x,z,angle,slide),...])]. slow: how fast the food's own clock runs. stop: distance past which loose slices drop.
- `dusty(h, fr, T, t0, amount=0.8, parts=('body', 'hair', 'eyebrows'))`: nutmeg settles on the face; amount grows quickly from t0
- `bread_mats()`
- `bread(bite=False)`: a slice of rye, flat in X (width) and Z (height), thin in Y
- `sandwich(bite=False, n=6)`: two slices and a proper stack, lying in the XZ plane
- `bill()`: a five dollar bill, a little curled, drawn from shapes, not a copy
- `coin()`
- `cane()`: white cane: handle at the origin, tip down -Z
- `sack()`: a laundry sack hanging from a fist at the origin
- `fabric_m()`

## den

[`films/one-bomb/film/den.py`](films/one-bomb/film/den.py) (in 14 films)

The back room: the sushi bar's shell turned gambling den, a green table under a low lamp, cards, the sword, the wallet, the tongue.

- `art()`: card faces and backs, drawn once
- `imat(n, f, rough=0.35)`
- `mesh(n, P, F, mats, idx=None, uv=None, smooth=False)`
- `new(n, me=None)`
- `half(s=0)`: half a deck (s=-1 or 1 along its length) or a whole one (0): origin at the middle of the whole deck's bottom
- `card(i=0)`: a single card: face up is +Z, a little bent
- `fan(n=7, k=0)`: an open hand of cards: held at the origin, spreading up +Y, faces towards +Z
- `katana()`: grip at the origin, blade up +Z, edge to -Y, like the kitchen knife but not for the kitchen
- `wallet(money=True)`
- `table()`
- `lamp()`
- `build(stool=True)`
- `light()`
- `tongue_mat()`
- class `Tongue(path, nood=None, r=0.017, tip=0.03)`, methods tick: path(t) -> list of points from the mouth to the tip, or None; nood(t) -> 0..1, how much of it, from the tip back, is already pasta
- `lash(a, b, u, sag=0.1, wob=0.0, t=0.0, n=40)`: points from a towards b, stretched u of the way

## dennis_vo

[`films/dennis-attorney-at-law/film/dennis_vo.py`](films/dennis-attorney-at-law/film/dennis_vo.py) (in 1 films)

dennis_vo.py ASSETS : Dennis as a lawyer on local TV. Kokoro says the lines in his own stand-in voice (free, on this computer), then each is pushed by shout.push's method: bigger melody, brighter, some vowels held.


## diner

[`films/dry-clean-only/film/diner.py`](films/dry-clean-only/film/diner.py) (in 21 films)

The diner. The counter runs along X at y=0, its top at Z0. The kitchen is at -Y, the customers and the street at +Y.

- `pal()`
- `floor()`
- `plate(R=0.15)`
- `fork(L=0.195)`: origin where a fist would hold it; tines along +Z, bowed towards +Y
- `knife()`
- `dispenser(at, yaw=0)`
- `bottle(at, col, name)`
- `shaker(at, col, cap)`
- class `Box()`: RAISINS
- `menu(lines)`: the board above the pass; the price keeps up with fashion
- `kitchen(M, lines=('SHORT STACK', 'butter & syrup', '$6'))`
- `front(M, open_=False, street=True)`: booths, windows, the door
- `stools(M)`
- `counter(M)`
- `condiments(M, home=(0.36, 0.05), box_=False, catch=False)`: a little town of things to hide behind
- `world()`
- `build(view, lines=None, cond=True)`: view: 'K' towards the kitchen, 'W' towards the windows

## docs

[`films/i-dont-know/film/docs.py`](films/i-dont-know/film/docs.py) (in 6 films)

docs.py FOLDER : writes README.md and SCRIPT.md of the film from the shot list


## dryeel

[`films/dry-clean-only/film/dryeel.py`](films/dry-clean-only/film/dryeel.py) (in 4 films)

Dry Eye Eel (and his gummy bears) from the avatar films, working inside a film of the other kind. His modules in dry/ have the same names as ours (eel.py, cast.py, ...), so they are imported apart. make() -> E, an Eel. E.put(x,y,yaw,...), hands, then E.done(t,open=,head=(forward,up,left),pitch=,yaw=,lid=,...) once per picture. gummies() -> gummy.Gummies

- class `_Find()`, methods find_spec, create_module, exec_module
- `load()`
- `make()`
- `parts(E)`
- `gummies(vox=0.032)`

## ducks

[`films/in-flight-meal/film/ducks.py`](films/in-flight-meal/film/ducks.py) (in 8 films)

Ducks in five colours that quack, look about, nod and fly, and Denise: a trench coat full of them. All face -Y.

- `inv_first(P, F)`: corners that sit on the same spot share one vertex, so the shading has no seams or dark dots
- `cap(P, F)`: the model has a small round hole in its chest: a fan of faces closes it
- `data()`: splits the duck (animaJS, MIT) into body, folded wings and spread wings
- `paint(kind, P, C, cl)`
- `coat()`
- `meshes(kind, tag='')`: body mesh with shape keys (quack, turn, nod, fly, shut), and the two spread wings
- class `Duck(kind='white', scale=1.0, own=False, tag='', wings=False)`, methods pose, face: one duck. own=True gives it its own face; otherwise ducks with the same kind and tag quack together
- `quacks(times, d=0.24)`
- `talk(vo, who, gain=1.0)`: bill or flap opening from the loudness of a line
- `trk(n)`
- `coat_mesh()`
- `tube(pts, rad, m, name, n=20)`
- class `Denise(glasses=True)`, methods pose, bill: trench coat, hat, wig, sunglasses, five ducks

## ears

[`films/not-beans/film/ears.py`](films/not-beans/film/ears.py) (in 1 films)

songcheck.py [who ...] : two speech recognisers listen to the singers alone and together

- `hear(r, a)`

## eaten

[`films/nugget/film/eaten.py`](films/nugget/film/eaten.py) (in 1 films)

Customers' hands that pick nuggets up, and the chosen nugget: dipped head first, bitten, still talking.

- `pinch(p, d, n, grip=30, **k)`: hand target whose fingertips meet at p. d: along the fingers, n: the way the palm faces
- `frame(p, up, front)`: matrix of the chosen one: p the bottom of the body, up along it, front the way the face looks
- `cap(n, lo=0.0392)`: a coat of honey mustard over the top of the head, with drips; r grows a little outside the crust
- `bite(n, objs, at=(0.013, -0.004, 0.0665), r=0.0275)`: a cutter that takes the top off, with tooth marks; returns it so that it can be moved in
- `crumbs(p, t0, frames, T, key, n=16)`

## eel

[`films/dry-clean-only/film/eel.py`](films/dry-clean-only/film/eel.py) (in 54 films)

The Moray Eel, businessman: a pinstripe suit, and out of its collar the neck and head of a laced moray.

- `smin(a, b, k)`
- `ell(X, Y, Z, c, r)`
- `cone(X, Y, Z, a, b, ra, rb, sx=1.0)`
- `build()`
- `skin()`
- `eel()`
- `briefcase()`: handle at the origin, hanging down -Z, long along Y

## effects

[`films/living-records/film/effects.py`](films/living-records/film/effects.py) (in 1 films)

effects.py : what is seen is heard. The song's own mix.py calls add() when FILM names this folder; it hands over its tools (put, noise, filt, X, Q ...) and its tracks. Times are seconds from the start of a shot, the same numbers as in shots.py.

- `add(G)`

## ew

[`films/dry-clean-only/film/ew.py`](films/dry-clean-only/film/ew.py) (in 24 films)

Eye Witness: a nervous man in a suit and a bow tie whose whole head is one eye. h=witness() -> a Folk (faces -Y, feet at h.ground). Shape keys on the lids: blinkA (half shut) then blink (shut), one after the other so the lid stays round; shock, frown, worry, aa ee oo mm (the lids do the talking). h.gaze(frames,T,fn): fn(t) -> (right, up) in degrees, where the pupil points; h.pupil(frames,T,fn): fn(t) -> size, 1 is normal.

- `eye_mat()`
- `witness()`

## extra

[`films/one-bomb/film/extra.py`](films/one-bomb/film/extra.py) (in 5 films)

extra.py KOKORO : the building's second line, and the little sung line at the end

- `save(n, v, w)`
- `bld(n, L, sp, vv, pit)`

## extras

[`films/time-out/film/extras.py`](films/time-out/film/extras.py) (in 3 films)

extras.py : small things that happen in Time Out: a hat that hangs in the air, chips, a coffee pot that goes on pouring, a grey slice, a holiday drink.

- `key(o, M, f, s=1.0)`
- `hatstay(R, w, t0, t1)`: he goes, the hat stays until t1
- `hatoff(R, w, at, rot)`
- `EAT(*T, rest=None)`: the bag in the left hand; a chip goes in at each T
- `chips(R, w, T, grey=False)`
- `POUR(pot, back=None)`: right hand on the coffee pot. back: the second she takes it again
- `pour(R, w, pot, mug, leave=None, back=None)`
- `topple(t0, t1)`: he leans on the wall, and finds out
- `greyslice(R, t0)`
- `specs(R, at, t0, t1)`: the glasses stay a little longer than what was behind them. Seen from the back
- `drink(R)`: a coconut, a straw, a small umbrella
- `strawhat(at)`
- `cream(R)`: who, me?
- `soggy(R, w, T, drips=(), k=0.45, mouth=None)`: a chip that has been away for centuries: it hangs from her fingers like a wet leaf. In at each T, out of sight afterwards
- `moldmat()`
- `moldy(seed, R=None)`: a slice from a very old sandwich, with fur
- `link_(o)`
- `nutlump(i)`: not a pinch of nutmeg. A piece of nutmeg
- `oldwords(R, t0, to, n=3, nuts=5, who='y', s=1.6, dur=0.55, floor=None)`: what he says when he has been away for three seconds
- `onthecounter(R, L, z=1.05)`: L: [(kind, seed, x, y, turned, second it lands)]
- `bib(R, t0=None)`: a napkin in its collar. It has thought about this
- `fork(R, i=1, s=1.0)`
- `crumbs(R, w, t0, n=16)`
- `EAT2(t0, t1, stay=False)`: to the mouth at t0, away again after t1
- `mouthchip(R, w, t0, t1, s=1.55)`: a chip where chips go. t0: it arrives, t1: CRUNCH

## fight

[`films/mess-him-up/film/fight.py`](films/mess-him-up/film/fight.py) (in 1 films)

fight.py : what MESS HIM UP needs on top of the town: the punch-drunk extras (wallet, shaker, steam, aura, comet, shock ring, a frog-shaped hole, a dry cleaner's rail) and the poses. Poses are written in the person's own directions: (left, forward, up) in metres from the chest.

- `bl(a, b, u)`
- `lerp_pose(a, b, u)`
- `P_(at, dir=(0, 1, 0), palm=(0, 0, -1), grip=70, pole=(0.6, -0.3, -0.8))`
- `between(keys, t, ease=smooth)`
- `arms(L=None, R=None, shake=0.0, sp=31.0)`: keys for the Left hand and the Right hand: [(second, P_(...)), ...] or f(t) -> P_
- `B_(hip=(0, 0, 0), pelvis=(0, 0, 0), chest=(0, 0, 0), knee=0.3, L=Z4, R=Z4, up=0.0)`
- `body(keys)`
- `tinted(m, name, col)`: puts a colour over a material; returns the slider
- `redden(h, fr, T, f)`
- `spots(ob, L, fr, T, co='co')`: sauce on clothes and skin. L=[(centre, radius, second it lands)], in the object's rest coordinates; co: an attribute to use instead of the vertices
- `skin_points(a, f, names=None)`: the outside of a person as he stands at frame f, for noodles to lie on: (tree, points, normals)
- `copy_mesh(L, keep=None, name='copy')`: these objects as they are now, as one still mesh in world coordinates
- `glow(name, col, power, edge=0.5, rim=False)`: light without a surface: strongest in the middle, or at the rim
- class `Aura(n=170, seed=2, col=(1.0, 0.36, 0.03), power=0.55)`, methods set: tongues of light that stand on a person. set(points on his skin now, how much)
- class `Trail(P, length=0.35, r=0.42, name='Trail', col=(1.0, 0.36, 0.05), power=2.6, core=True)`, methods tick: a tail of fire along a path: P(seconds) -> place; runs back `len` seconds
- `ring(fr, T, t0, at, r1=7.0, life=0.8, normal=(0, 0, 1), thick=0.35, col=(1, 0.85, 0.6), power=1.3)`: a shock wave: a flat ring of light that runs outwards
- `bolt(fr, T, t0, a, b, seed=1, life=0.16)`: lightning
- `wallet()`
- `shaker()`: a protein shaker. Origin in the middle of the fist, stands along Z
- `frog_outline(k=1.0)`: a frog with his arms and legs out, as seen from the front
- `hole(at, k=1.0, when=None)`: a hole in the shop front, in the shape of a frog, with broken wall round it. A dark place behind it
- `cracks(at, R=2.0, seed=3)`: the ground, broken from one point
- `film_mat()`
- `bag(z0, z1, rx=0.4, ry=0.33, parent=None)`: a dry cleaner's plastic cover: closed over the shoulders, open below
- `hanger(z, parent=None, w=0.27, up=0.3)`
- `rail(x0, x1, y, z)`
- `coat(col, parent, z, seed=1)`: somebody else's clothes, in a bag
- `ticket(s, parent, at, turn=0)`
- `hanky(at)`: a clean handkerchief for the prize to lie on
- `stain(h, ST, hits, fr, T)`: ST: [(which hit, 'suit'|'head', x, z, radius)]. hits: {hit: second it lands (-9 = before)}. x to his left; on the suit z from the ground, on the head in the head's own measure
- class `Steam(a, f, seed=4, ear=(0.082, 0.02, 0.085))`, methods tick: steam out of both ears
- class `AuraOn(a, f, wind=lambda t: (0, 0, 1), size=1.0, **k)`, methods tick
- `with_shaker(until=None, floor=WK)`: he carries it in his right hand, until he lets go
- `rip(t0, z=0.92)`: he tears his top off: two halves fly away. The same top is underneath
- `steam(f)`
- `aura(f, **k)`
- `tear(t0, side=-1)`
- `floaters(f)`: bins and pebbles that no longer weigh anything. f(t): height 0..1
- `bolts(L)`
- `ringat(t0, at, **k)`
- `cracked(at, R_=2.0)`
- `trail(P, t0=-9, t1=99, **k)`
- `puffat(t0, at, size, n=9, seed=0, **k)`
- `flashat(t0, at, w, **k)`
- `bitsat(t0, at, kinds, **k)`
- `rubble(t0, at, n=60, seed=2, cone=None, v=(2.0, 8.0))`: lumps of wall that fly out and lie down
- `frog_hole(at, k=1.0, t0=-9)`
- `wisps(L, seed=5, size=0.1, col=(0.3, 0.3, 0.31))`: thin smoke going up from places. L: [(x,y,z)] or f(t)->[...]
- `soot(R)`
- `cleaned(at, z, sway)`: the dry cleaner's rail: the frog in his bag, and other people's coats
- `clouds(t0)`: a floor of cloud, and the hole he makes in it
- `frogfeet(R)`: his own feet: long toes with round tips
- `leftover(h, hits, fr, T)`: noodles that stay on him: one over his head after the second hit, one on his shoulder after the first
- `reach(goal, amt, sag=0.06, ends=0.2)`: the middle finger reaches out for goal(R,t); the others hang
- `nose(R, t)`
- `lapel(R, t)`
- `tear_mat()`: clear water: you see the skin through it, brighter, and a hard highlight

## flamesim

[`films/one-bomb/film/flamesim.py`](films/one-bomb/film/flamesim.py) (in 2 films)

flamesim.py : makes fire, smoke and water spray once and stores them as picture atlases (8x8 frames, looping). flame.png: a flame that burns upwards; ball.png: a burst of fire (age 0..1); smoke.png: a puff of smoke (age); spray.png: a burst of water (age).

- `ramp(T)`: temperature -> colour (scene values) and cover
- `atlas(F, name, size)`
- `edge(H, W, m=0.1)`
- `noise(r, H, W, s, n=1)`
- `fbm(r, N, base=0.16, oct=5)`
- `puff(kind, seed, N=192, frames=64)`: a round burst that rolls outwards: warped noise on a growing ball
- `tongues(seed, H=280, W=200, frames=64, blend=18)`: tongues of flame: noise that streams upwards and eats into a flame-shaped body
- `one(k)`

## fly

[`films/in-flight-meal/film/fly.py`](films/in-flight-meal/film/fly.py) (in 1 films)

A person in the air. Fly(person, pose=fn, path=fn): pose(t) says where the limbs point, path(t) gives the matrix of the body's middle. Directions are in the person's own space: they face -Y, up is Z, their left is +X.

- class `Fly(person, pose, path, look=None, hands=None, clip_name='77_02')`, methods world, solve
- `flap(rate=2.3, amp=52, mid=12, legs=0.0, ph=0.0, one=None, stop=None)`: regular human arms, used as wings. one: 'Left' keeps that arm out of it
- `bob(t, rate=2.3, amp=0.1, ph=0.0)`
- `flail(seed=0, k=1.0, rate=1.0, sit=False)`
- `still(arms=None, sit=False, spine=(4, 0))`: standing or sitting quietly; arms={S:(upper,fore)}
- `P(at, yaw=0.0, pitch=0.0, roll=0.0)`: a place in the air. pitch 90 = flat on the front, head first

## folk

[`films/dry-clean-only/film/folk.py`](films/dry-clean-only/film/folk.py) (in 67 films)

The cast of "Tandem": the pig man, his extra legs, the granny, the gym man. Built on people.Person (CC0 MakeHuman data).

- `b2mh(B)`
- class `Folk(cfg)`: Person with a jaw that carries the lower teeth and tongue, and an optional sculpt of the bare body
- `neighbours(F, n)`
- `relax(B, E, m, it)`: smooths the vertices in mask m (0..1), the others hold still
- `pig_sculpt(s)`
- `pig_skin(h, m=None)`: pink hide: darker snout and ears, muddy speckles, a rosy flush
- `attrs(ob, **k)`
- `pig_ear(sx, m, sk)`: a big soft ear, broad at the root, folding forward at the tip
- `fuzz(h, n=5200, seed=4)`: pale bristles all over the head, a ragged tuft on top
- `overalls(s, name, meta)`: worn denim over a red gingham shirt; the garment's own picture says which is which (the shirt is white)
- `sneaker(col)`
- `rosy(h)`
- `pig(dress=None, light=False)`
- `trotter(h, side, skin)`: a cloven hoof on the end of a bare leg
- `pig_legs(sides=('Left', 'Right'))`: only the legs of a second pig, bare, with trotters
- `fem(eth, old, w='averageweight')`
- `grey_hair(h, a=(0.1, 0.1, 0.1), b=(0.8, 0.79, 0.76), pos=0.5)`
- `granny()`
- `gymbro()`

## food

[`films/dry-clean-only/film/food.py`](films/dry-clean-only/film/food.py) (in 56 films)

Taco shoes, cheeseburgers with a money band, the skateboard, and everything that flies when things explode.

- `noisy(name, cols, scale, rough=0.6, bump=0.4, dist=0.002, detail=5, **k)`: procedural food surface: a colour ramp over noise in the object's own space, plus a bump
- `own(me)`
- `mesh(name, P, F, m, smooth=True)`
- `obj(me, name=None)`
- `blob(seed, r, m, name='blob', squash=0.8, sub=2, amp=0.35)`
- `leaf(seed, L=0.07, W=0.035, ruf=0.01)`: a ruffled strip of lettuce, along X, curling up in Z
- `shred(seed, L=0.04, w=0.0032)`
- `shard(seed)`: a broken piece of taco shell
- `cube(s=0.013)`
- `piece(kind, seed)`
- `reset()`
- `rag(s)`
- `button()`
- `WATER()`
- `seashell(s)`
- `bill_mesh()`
- `rim(u)`
- `taco(cx, cy, g, ankle, seed=1, k=1.0)`: one taco, fold on the ground, standing round a foot. cx,cy: middle of it, g: ground height. returns one object
- `join(objs, name)`: like props.join but the food keeps its own surface coordinates
- `wear(h)`: puts a taco on each foot of a person
- `lathe(prof, m, n=40, name='l', wob=0, seed=0)`
- `cheese_mesh(R=0.056, z0=0, droop=0.02)`
- `burger(band=True)`: 11 cm wide, sitting on z=0
- `board()`
- `debris(fr, T, t0, src, kinds, seed=1, speed=(1.5, 5.0), up=1.2, floor=0.0, slow=1.0, drag=0.9, cone=None, spread=0.1, big=1.0, ty=None)`: kinds: {piece: how many}. src: point. cone: (direction, narrowness) or None for all round. They bounce once or twice and lie still.
- `flash(fr, T, t0, at, watts=900, col=(1, 0.8, 0.45))`
- `puff(fr, T, t0, at, size=1.0, n=9, seed=0, col=(0.93, 0.9, 0.84), slow=1.0, life=1.5)`: a cartoon burst of rolling smoke balls

## frogs

[`films/one-bomb/film/frogs.py`](films/one-bomb/film/frogs.py) (in 13 films)

The Yakuza Frogs: suits, wide wet heads that talk, croaking throats, gold eyes that blink one at a time. frog('boss'|'deal'|'big'|'small')

- `mline(y)`
- `build()`
- `skin(kind)`
- `eye_mat(kind)`
- `ball(r, half=False, n=36, k=22)`
- `frog(kind)`

## fx

[`films/one-bomb/film/fx.py`](films/one-bomb/film/fx.py) (in 31 films)

Fight effects: gunfire, bullets sliced into sushi, glowing knife arcs, shock rings, the sushi tornado.

- `glow(name, col, power, fade=False)`: light only, no surface; with fade the 'a' vertex colour sets how solid it is
- `only(o, f)`
- `sheet(name, P, A, m)`: a strip from rows of points P[i][j] with strengths A[i][j]
- `arcs(d, fr, T, chef)`: light left behind by the blade
- `aim(a, t)`
- `guns(d, fr, T, chef, team, rifle)`: eight rifles fire; every bullet meets the knife and leaves as sushi
- `ring(d, fr, T)`: a flat shock wave: centre, start, size, and the direction it faces
- `tornado(d, fr, T)`: sushi, splinters and streaks of light circling a point
- `extra(shot, fr, T, chef, team, key, rifle)`

## fxchef

[`films/rugnarok/rugn/fxchef.py`](films/rugnarok/rugn/fxchef.py) (in 1 films)

Fight effects: gunfire, bullets sliced into sushi, glowing knife arcs, shock rings, the sushi tornado.

- `glow(name, col, power, fade=False)`: light only, no surface; with fade the 'a' vertex colour sets how solid it is
- `only(o, f)`
- `sheet(name, P, A, m)`: a strip from rows of points P[i][j] with strengths A[i][j]
- `arcs(d, fr, T, chef)`: light left behind by the blade
- `aim(a, t)`
- `guns(d, fr, T, chef, team, rifle)`: eight rifles fire; every bullet meets the knife and leaves as sushi
- `ring(d, fr, T)`: a flat shock wave: centre, start, size, and the direction it faces
- `tornado(d, fr, T)`: sushi, splinters and streaks of light circling a point
- `extra(shot, fr, T, chef, team, key, rifle)`

## game

[`films/one-bomb/film/game.py`](films/one-bomb/film/game.py) (in 26 films)

the game on the giant screen: a 2 second loop, 48 pictures


## gary

[`films/first-national-bank/film/gary.py`](films/first-national-bank/film/gary.py) (in 4 films)

Gary: a vending machine with eyes, a flap for a mouth, a bow tie, and nothing but ducks. Faces -Y, stands on z=0.

- `T(s, at, size, m, font='ExtraBold', depth=0.0008)`
- class `Gary()`, methods pose, spin

## gear

[`films/dry-clean-only/film/gear.py`](films/dry-clean-only/film/gear.py) (in 61 films)

The POCKETMAX: a handheld the size of a television, its rubber neck strap, the X-ray spine, and the living room.

- `screen_mat(power=2.2)`
- `show(frame)`
- `console()`: local axes: X width, Y up the screen, Z out of the screen
- `rail(pts, n=40)`: an even, smooth line through a few points (Catmull-Rom)
- class `Strap(n=40)`, methods key: thick slingshot rubber from one side of the console, round the back of the neck, to the other side
- `tv(at)`
- `room(ceil=True)`
- `area(at, to, size, watts, col=(1, 1, 1))`
- `light()`
- `glass(name, col, edge, core, power)`: light at the edges of a body, clear in the middle
- `bone_mat()`
- `vertebra(i, m)`

## goatsong

[`films/living-records/film/goatsong.py`](films/living-records/film/goatsong.py) (in 1 films)

goatsong.py KOKORO_FOLDER : the last line, sung by the goat in the tie, in the voice he has in Say It Out Loud. Writes vo/g_song.mp3 and its syllables to words.json


## goods

[`films/one-bomb/film/goods.py`](films/one-bomb/film/goods.py) (in 13 films)

The contraband: bread, bananas, a lamp in a tie, a gnome in a pram, one carton of milk. And the mall cop's scooter, the folding table.

- `grp(L, name='grp')`: parent a list of objects to one empty
- `flat(s, at, size, col, rot=(90, 0, 0), emit=0)`
- `sign(L, at, w, h, bg, rot=0, emit=0, th=0.03, name='sign')`: a board facing -Y (before rot degrees about Z). L=[(text,size,z,colour)]
- `bread()`: a tin loaf, scored on top: 28 cm long, sits on z=0
- class `Case(loaf=True)`, methods open: steel briefcase lying flat, hinge at the back (+Y); origin at the middle of the bottom. open(f,deg)
- `banana_mat()`
- `banana(L=0.2, R=0.0185)`: one banana along Z, centred, bowed towards -Y at the ends
- `stuffed(h, seed=1, n=9)`: bananas down the collar, out of the pockets and up the sleeves
- `envelope()`: fat with money; origin in the middle, faces -Y
- class `Cousin(at)`, methods on: a floor lamp in a hat and tie
- `pram()`: faces -Y (the baby looks at -Y); handle at +Y, 1.02 high. Returns the root
- `bonnet()`: a frilly baby bonnet, about the size of a gnome's head (radius 6 cm), opening towards -Y
- class `Cooler()`, methods open: red and white, DO NOT OPEN on the side facing -Y; lid hinged at the back. Origin: middle of the bottom
- `milk()`
- `scooter()`: two wheels, one platform (22 cm high), a stalk. Faces -Y
- `card_table()`

## gown

[`films/dry-clean-only/film/gown.py`](films/dry-clean-only/film/gown.py) (in 27 films)

Judge Berber and the prosecutor. The wig is the only judge's wig in the world made of pure wool.

- `rolls(h, m)`: horsehair-style court wig: a cap of tight sausage curls, two long falls at the sides
- `robe(h)`
- `judge()`
- `prosecutor()`
- `clown()`

## grade

[`films/rug-pull-3/rug3/grade.py`](films/rug-pull-3/rug3/grade.py) (in 1 films)

Finishing on the rendered picture: a soft glow for the underground shots, and the sky going dark.

- `grade(im, shot, t)`

## grid

[`films/farty-boys-promo/film/grid.py`](films/farty-boys-promo/film/grid.py) (in 8 films)

grid.py OUT.jpg COLS files... : test pictures side by side


## gull

[`films/in-flight-meal/film/gull.py`](films/in-flight-meal/film/gull.py) (in 3 films)

The seagull, made from the project's duck: longer legs, narrow hooked bill, grey wings with black tips, a pale eye that has seen things. Faces -Y.

- `rotx(Q, a, w=1.0)`
- class `Gull(wings=True)`, methods pose

## gum

[`films/bear-trap/film/gum.py`](films/bear-trap/film/gum.py) (in 2 films)

THE GUMMY BEAR EMPORIUM, a commercial for Volume 3. The shop, its jars, the hole in the wall to Tracksuit Suits, and the two arms that come through it. It plugs itself into v3.py: a set called 'gum', a seller called y (the man in the loud shirt from Noise Complaint), and new things and world keys. world: gone=[jar numbers] or fraction 0..1 jars that are already stolen when the shot starts arms=[dict(kind='claw'|'eel', jobs=[dict(t=.4, what=jar number | 'name of a thing' | (x,y,z), pull=.3, out=.2)])] an arm shoots out of the hole at t, and comes back with it flap=f(t) the poster that hides the hole, 0 shut .. 1 wide open crab=dict(...) the Tracksuit Crab himself, behind the hole; eel=dict(...) Dry Eye Eel beside him burst=(x,y,z,n,t0) gummy bears that fly; counter=0 takes the counter away

- `jarpos(i)`
- `reset()`
- `gums()`
- `heap(col, pts, size, seed=1)`: one mesh of many bears. col None: every colour
- `glass()`
- `jar(col='red')`: a fat glass jar with a pink lid, 30 cm, full of bears. Stands on z=0
- `onebear(col='green', size=0.05)`
- `dollar()`: one dollar. Lies in the XZ plane, faces -Y
- `guy(d)`: the man in the loud shirt. His name tag says what he is
- `tag(s=1.0)`
- `KEEP_tag()`
- `wall(m, hole)`: the shared wall, with a hole that somebody made in a hurry
- `poster()`: hangs from its top edge: origin there
- `shop(W)`
- class `Arm(kind)`, methods put: a sleeve as long as it has to be. kind 'claw' (the crab, blue) or 'eel' (Dry Eye Eel, red, a hand)
- class `Thief(a, things)`, methods tick: plays the jobs of one arm, and drags what it takes along
- `gone(W)`
- `place(shot, fr, T, key, hide, THING, TICK)`
- `extras(shot, A, fr, T, key, hide, THING, TICK)`
- `dryeye(k, TICK)`: Dry Eye Eel himself, from dryeel.py. k: at, yaw, and what E.done() takes (numbers or f(t))

## gummy

[`films/bear-trap/film/gummy.py`](films/bear-trap/film/gummy.py) (in 2 films)

Gummy bears and gummy boogers. Standalone: needs only bpy and numpy. from gummy import Gummies g=Gummies() # builds the meshes and materials once o=g.bear('red', size=.022) # new linked object, height=size metres, stands on z=0, faces -Y; colours: red orange yellow green clear o=g.booger(i, size=.022) # i picks one of 3 shapes: a bear that has sagged into snot g.pile(list_of_(x,y,z), size, booger=False, seed=0) # many instances

- class `Gummies(vox=0.032)`, methods bear, booger, pile

## haunt

[`films/return-window/film/haunt.py`](films/return-window/film/haunt.py) (in 1 films)

The haunted blender. Origin at the middle of its foot, Z up, its face looks along -Y. It speaks with a glowing mouth inside the glass.

- `jr(z)`
- `lathe(P, m, name, n=48)`
- `glass()`
- `ghost()`: swirling green stuff; 'swirl' turns it, 'power' is how bright it is
- `on_jar(x, z, off=0.004)`
- `grid(fn, nu, nv)`
- `patch(name, base, shapes, nu, nv, m)`
- `eye(sx, m, big=1.0)`: angry: a slanted wedge; sad: slants the other way; wide: round; shut: a line
- `mouth(m)`
- class `Haunt(lid=True)`, methods bake, tail
- `upright(p, yaw=0, pitch=0, roll=0)`

## hear

[`films/bear-trap/film/hear.py`](films/bear-trap/film/hear.py) (in 19 films)

hear.py [MIX.wav] : two speech recognisers listen to every line: alone, in the mix, and in the mix as a phone in a noisy room plays it

- `engines()`
- `load(p)`
- `hear(r, a, pad=0.4)`
- `norm(s)`
- `phone(a, snr=14)`: a small speaker, across a room with some noise

## hear3

[`films/dry-clean-only/film/hear3.py`](films/dry-clean-only/film/hear3.py) (in 8 films)

hear3.py [AD MIX.wav] : two speech recognisers listen to every line alone, or in a mix (also as a phone in a noisy room plays it)


## hearlines

[`films/not-beans/film/hearlines.py`](films/not-beans/film/hearlines.py) (in 4 films)

hearlines.py : the two recognisers listen to every recorded line by itself


## hearmix

[`films/i-dont-know/film/hearmix.py`](films/i-dont-know/film/hearmix.py) (in 6 films)

hearmix.py [FILE] a-b ... : two speech recognisers listen to the finished sound (out/mix.wav, or a film) between these beats of the song, or between seconds with an s in front


## home

[`films/dry-clean-only/film/home.py`](films/dry-clean-only/film/home.py) (in 32 films)

Shrimp's dining room, his wife (spaghetti), and the evidence. home(door) builds the room; Wife(...) is a person-shaped figure of noodles that can slump into a pile on her chair; burns() are the two marks on the wall; suspect() is a meatball.

- `flame(at, k=1.0)`
- `burns(y=0.0, z=EYE, d=0.034)`: two round scorch marks, side by side, in the wall behind her
- `plate(at, food=True)`
- `ladyhat()`: a small red hat with a flower. Origin under the crown
- `suspect(at, r=0.06, seed=3)`
- `home(door=0.0, lamp=1.0, settings=True)`
- class `Wife(w, slump=None, pile=False, at=(WX - 0.03, 0))`, methods tick: spaghetti in the shape of a lady at table. slump: the second she lets go (None: never). pile=True: she already has.
- class `Wisp(w, src, L=0.34, n=3, seed=0, k=1.0, fade=None)`, methods geo, tick: thin curling smoke that rises from src(t)
- `darken(h)`: the other one: hat, coat, and nothing else to be seen

## house

[`films/not-beans/film/house.py`](films/not-beans/film/house.py) (in 4 films)

The zebra's house. pad(): his front room, x along the room, front door in the wall at -X. yard(): the outside, front door at (0,3) facing -Y, path, pavement, street. Both return a dict; 'door' is a function key(frame, 0 shut .. 1 wide open).

- `paper()`
- `portrait(at, w, rot=0)`
- `leaf(hinge, axis_deg, w=1.26, h=2.13, out=False)`: the front door: purple, gold studs, a lion-size knocker. Hinged at its left edge; leaf runs along local +X
- `neon(txt, at, size, col, rot=(90, 0, 0), emit=9, w=0.0)`
- `ball(at, r=0.24)`
- `pad(sofa=True, lampgone=False)`
- `siding(name, col)`
- `gable(x0, x1, y0, y1, z, rise, m, over=0.35)`
- `window(x, y, z, w, h, glow, tr, face=-1)`
- `yard()`
- `cupboard()`: looking out from inside a kitchen cupboard; opening at y=0, camera behind it at +y
- `cup()`: looking up out of a coffee cup; the rim is at z=.16

## hunt

[`films/farty-boys-promo/film/hunt.py`](films/farty-boys-promo/film/hunt.py) (in 4 films)

What Root Cause adds to Noise Complaint: burglars, the bullet tree's face, the flower pot that shakes, the tear, the city on fire. extras(...) is called for every shot, after the people are placed.

- `water()`: clear, with a bright edge
- `beanie()`
- `burglar(i=0)`: striped shirt, mask, and a sack that says it is not his
- `sack(words=('NOT', 'MINE'), fat=1.0)`
- `visage(at, R, yaw, fr, T, key, vo, d)`: d: look (degrees left/right, a function of time), brow, blinks, gape. Speaks the lines that begin with t
- `limp(A, k, fr, T, TICK)`: one noodle, held like a weapon. droop(t): 0 straight .. 1 hanging
- `noodlehand(A, fr, T, key)`
- `dust(k, fr, T, TICK)`: earth that comes off the ceiling at every thump: box (x0,x1,y0,y1,z)
- `label(at, turn, s=1.0)`: the care label that came with the tree
- `drops(k, fr, T, TICK)`: the last of the water, jumping out of the pot at each thump: c centre, r radius
- `tear(A, k, fr, T, TICK)`: slides out of his eye at t0, down, and lets go at t1
- `splash(k, TICK)`: a drop lands at t0 on a root; light runs away along it
- `plop(A, k, fr, T, key, hide)`: what comes out of the barrel when the bullet is a raisin
- `city(shot, W, fr, T, TICK, key, hide)`: seen from the hill. Everything that can burn does
- `extras(shot, A, fr, T, TICK, key, hide, THING)`

## join

[`films/living-records/film/join.py`](films/living-records/film/join.py) (in 8 films)

join.py OUT.mp4 : checks that every picture is there, writes the title and the credits on the last shot, and makes the film with its sound (out/mix.wav). SRC=out/draft, BR=2600 (kbit/s), ANY=1 for a rough cut that holds the last picture there is

- `over(p, q, dr)`

## jugg

[`films/i-dont-know/film/jugg.py`](films/i-dont-know/film/jugg.py) (in 1 films)

Juggernaut: a very large chinchilla on two legs, with a small handbag. Her fur is so dense that spaghetti only happens to the top of it. h=juggernaut(spots=[...]) -> a Folk (rig faces -Y, feet at h.ground, about 2.15 m to the ears). The fur is one mesh of soft tufts that moves with the rig; h.patches[i] is the fur round spot i, h.noodles[i] the spaghetti that takes its place. A spot is (turn, height): degrees round the body from the front, metres above the floor. Shape keys on the head: aa ee oo mm ff gape chew (mouth), frown shock smile (ears), lids() for the eyelids, gaze_x gaze_z. bag(): the handbag. donut(bites)

- `sculpt(s)`
- `cached(name, make)`
- `cubes(fn, lo, hi, h)`
- `normals(v, F)`
- `headform(X, Y, Z)`
- `jawweight(v)`
- `jaw(P, w, deg)`
- `facial(P, w, front)`: the same mouth shapes for skin and for fur. front: how much a point belongs to the lips
- `earform(sx, n=34, k=12)`: round, thin, far too large
- `turned(P, o, ax, deg)`
- `torsoform(X, Y, Z)`
- `limb(a, b, c, r)`
- `lids(val, bl)`: how much of which eyelid shape: val, the face (frown, shock, smile); bl, how far into a blink (0 to 1)
- `roots(v, F, n, rg, dens=None)`
- `tufts(p, n, flow, L, w, rg)`: soft three-sided blades. p, n, flow (N,3); L, w (N,) -> verts (N*10,3), faces, how far along (N*10)
- `furmesh(h, name, p, n, flow, L, w, W, white, rg, bone=None, shapes=None, dark=None)`: W: (N, bones) weights per tuft, or bone: the whole of it on one bone
- `furmat()`
- `noodle_mesh(h, name, c, nr, W, rg, n=95, R=0.105, out=0.1)`: a patch of spaghetti that grows where fur was
- `juggernaut(spots=(), R=0.115, light=1.0)`
- `hidden(s)`: only hands and feet are bare
- `paws(h)`
- `skinmat()`
- `put(o, k, x)`
- `head(h, lay, rg, light)`
- `tail(h, rg, light)`: a bottle brush
- `bag()`: a very small, very good handbag. Origin at the top of the handle
- `donut(bites=0, big=1.35)`: pink, with sprinkles. bites: how many are gone, always from the same side. Flat, hole along Z

## kitchen

[`films/ghost-toasters/gt/kitchen.py`](films/ghost-toasters/gt/kitchen.py) (in 1 films)

Granny's kitchen and its haunted appliances. Back wall y=2.6, front wall y=-3.4, side walls x=-3.4 and 3.3, floor z=0.

- class `Eyes(parent, at, sep, r, col=EYE, lid=None, one=False)`, methods key: two glowing eyes with slit pupils and heavy lids; key(frame, open 0..1, look (x,z) -1..1, anger 0..1)
- `cone(p, h, r, m, n=8)`
- class `Thing(at, turn=0)`, methods key, lamp: a movable appliance: root empty at its base, home matrix, eyes, and a mouth function
- `fridge()`
- `toaster()`
- `washer()`
- `stove()`
- `microwave()`
- `kettle()`
- `plug()`
- class `Kitchen(front=True, doors=None)`, methods lights

## kitset

[`films/dry-clean-only/film/kitset.py`](films/dry-clean-only/film/kitset.py) (in 58 films)

film.py PROJECT.json MODE [--shot ID] [--frames A-B] MODE: board (one or more stills per shot) | animatic (rough video frames) | still | final

- `mat_from(lib, name, scale=1.0, tint=None)`
- `quad(name, corners, mat, uvscale=1.0)`: Flat panel with metric UVs. corners counter-clockwise seen from inside the room.
- `box(name, lo, hi, mat)`
- `plain(name, col, rough=0.5, metal=0.0)`
- `build_room(r, lib)`
- `print_panel(p)`: A simple abstract print that hangs inside a picture frame.
- `place(lib, p)`
- `lights(cfg, lib)`
- `camera(shot, fps, human)`
- `face(human, shot, fps)`
- `setup(P, shot, mode)`

## laundro

[`films/one-bomb/film/laundro.py`](films/one-bomb/film/laundro.py) (in 26 films)

The laundromat: washers, dryers, folding table, counter, and the change machine nobody mentions.

- `tiles()`
- `tumble(i, cols)`: wet clothes behind a round glass door; the 'turn' value spins them
- `machine(name, at, w, h, d, z, i, face, num=None, dark=False)`: front loader; face: rotation about Z of its front (0 = facing -Y)
- `sign(txt, at, size, w, h, face, col=(1.0, 0.16, 0.04), power=5.0, back=(0.02, 0.02, 0.025))`
- `change_machine()`
- `quadwall()`
- `shopfront()`: left wall: glass door and window on a wet blue street at night
- `table(at, w=1.9, d=0.8, h=0.9)`
- `towels(at, n, cols, w=0.34, d=0.26, seed=0)`
- `basket(at, turn=0.0, col=(0.85, 0.84, 0.8), fill=((0.8, 0.78, 0.7), (0.05, 0.15, 0.4)), seed=1, name='basket')`
- `chair(at, turn, col)`
- `counter()`
- `soap()`: boxes of powder on a shelf over the washers
- `build(full=True)`
- `spin(fr, T, rate=lambda n, t: 1.0)`
- `light()`

## law

[`films/dry-clean-only/film/law.py`](films/dry-clean-only/film/law.py) (in 11 films)

Dennis's commercial: the courtroom, three exhibits that can be eaten, an empty stand, and the book.

- `view()`
- `join(L, name)`
- `court(far=False)`
- `eat(objs, bites, t0, fr, T, rag=0.03, rest=False)`: bites: [(x,y,z,r)] in the world. objs must not move
- `card(txt, w=0.62, h=0.2, s=0.105)`: an exhibit card, facing -Y, on its own origin
- `stand(x, y, T=1.72, letter=None)`: a brass post with a clip on top
- `plinth(x, y, h=1.06, w=0.52)`
- `knit(name, col)`
- `skimask(at, s=1.0)`
- `crowbar(length=0.62, bitten=False)`: lies along X, middle at the origin; bitten: only the hook end is left
- `car(at, turn=90, s=0.93)`
- `scrap(w=0.17, h=0.15)`
- `book(piles=None)`
- `extras(shot, A, fr, T, key, hide, THING)`

## lensspit

[`films/tonys-pizza/film/lensspit.py`](films/tonys-pizza/film/lensspit.py) (in 1 films)

lensspit.py : spit on the lens. on_glass(im, t) -> the picture seen through it, t seconds after it lands. A height field of round drops bends the picture behind it, with a dark rim and a window's shine.

- `height(t, w, h)`
- `on_glass(im, t)`

## levi

[`films/rugnarok/rugn/levi.py`](films/rugnarok/rugn/levi.py) (in 1 films)

The rug Leviathan: the Cheeto Clown from the waist up, thirteen times life size, on a sea serpent's body shingled with rugs, with a hood and tentacles of rugs.

- `rug_mats()`
- `mesh_uv(name, co, F, UV, MI, mats, smooth_=True)`
- `spline(P, n=24)`
- `frames(P, S, f0)`: points, tangents and carried normals at arc lengths S (extrapolated at both ends)
- class `Shingles(L=105.0, R=3.55, step=2.9, plen=5.0, n=6, seed=3)`, methods rad, at, make: the serpent's body: rings of overlapping rugs. at(P,f0,t) gives every vertex for a path P that starts at the waist
- class `Arms(k=8, R=1.05, seed=2)`, methods at, make: tentacles: long rolled rugs
- `hood(h)`: rugs standing out behind the head like a cobra's hood
- `strip_legs(h)`
- class `Levi(K=13.0, body=True, arms=8, light=True)`, methods frame, tail, wave
- `curl_fist(g=78)`

## lines

[`films/farty-boys-promo/film/lines.py`](films/farty-boys-promo/film/lines.py) (in 4 films)

Every line of the FARTY BOYS promo. | is a pause. The promise is Ken's: "Come down to the Farty Boys, you can become a Farty Boy."


## lines_rec

[`films/one-bomb/film/lines_rec.py`](films/one-bomb/film/lines_rec.py) (in 1 films)

lines_rec.py KOKORO_FOLDER : cuts the ElevenLabs takes in raw/ into lines (by loudness) and records the new characters with Kokoro. Writes vo/*.mp3 and words.json

- `save(n, v, words)`
- `runs(v, gap=0.16)`

## lips

[`films/dry-clean-only/film/lips.py`](films/dry-clean-only/film/lips.py) (in 71 films)

Lip movement from a voice recording and its words: loudness decides how far, the letters decide the shape.

- `wav(n)`
- `track(n, dt=1 / 120)`
- `mouth(vo, t, who)`: vo: [(line,start)] ; returns viseme weights at shot time t for speaker 'c' or 'm' and loudness

## loot

[`films/not-beans/film/loot.py`](films/not-beans/film/loot.py) (in 5 films)

What he steals, each standing on z=0 with its front to -Y: vase, lamp, toilet, atm, and his own shell. MAKE[name]() -> object with .root

- class `Thing()`
- `thing(L, name)`
- `porcelain()`
- `turned(prof, m, n=64, name='turned')`: a lathe with a picture wrapped round it
- `spline(K, n=60)`
- `vase()`
- `lamp()`
- `toilet()`
- `atm()`
- `shell()`
- `smoke(src, fr, T, seed=0, h=1.1, w=0.16, strength=0.55)`: a lazy curl of smoke from a moving point src(t): soft upright ribbons that drift

## lovely

[`films/cant-stop-the-magic/film/lovely.py`](films/cant-stop-the-magic/film/lovely.py) (in 1 films)

lovely.py : A LOVELY BOOK, from Mood Lighting (sets2.py), by itself.

- class `GD()`, methods grp
- `book(open_=False)`: A LOVELY BOOK, 17 x 24 cm. Closed: flat in X (width) and Z (height), front to -Y, middle at the origin. Open: lies back to -Y... the pages face +Y

## lrset

[`films/a-regular-guy/film/lrset.py`](films/a-regular-guy/film/lrset.py) (in 7 films)

Sets for LUNCH RUN: home-made grass, trees, sky, lamps and shop fronts (no downloads), the country road from Tandem, and a street that can run downhill.

- `tex_png(name, fn)`: small tiling pictures made once with numpy
- `leafmat(name, c0, c1, trans=0.35)`
- `tuft(i)`
- `dandelion(i)`
- `leaves(pts, size, m, seed, name)`: a cloud of small two-sided leaf sprays
- `tree(seed, kind=0)`: trunk, forked limbs and leaf clumps on them; about five metres tall
- `shrub(seed)`
- `asset(n, part=None)`
- `clear()`
- `lamp()`
- `hydrant()`
- `bin_()`
- `planter()`
- `cover()`: a cast-iron manhole cover and its frame
- `imported(path, at, turn=0, scale=1, keep=None)`: stands in for setpieces.imported: a fresh copy of one of the things above
- `sky(res, spp, sun=SUN, energy=4.4, clouds=0.52, strength=0.95)`
- `panel(lines, at, w, h, col, turn=0, frame=(0.86, 0.86, 0.82), depth=0.03, parent=None)`: a painted board facing -Y; lines=[(text,size,z,colour)]
- `billboard(at, turn=0)`

## make_flora

[`films/a-regular-day/film/make_flora.py`](films/a-regular-day/film/make_flora.py) (in 1 films)


## man

[`films/a-regular-guy/film/man.py`](films/a-regular-guy/film/man.py) (in 5 films)

The man from "Business Is Good": gold suit, disco-ball glasses, pointed teeth, and a body that comes apart. h=man(lost={'armL','armR','legR','legL','body'}) builds him without those parts; h.region['armL'] are the meshes of one part. freeze(h,'armL',joint) turns a part, in the pose of the current frame, into one loose object.

- `ham()`: what he is made of: a slice of ham
- `sparkle(m)`: every tile catches a different coloured disco light as he moves
- `glasses(h)`: two mirror balls in gold rims
- `fangs(h)`: every tooth is a point
- `split(h, cuts, keep=False)`: cuts every mesh at the joints in `cuts` and gives each part its own objects (h.region); with keep the uncut meshes stay in h.whole, for the time before the accident
- `gone(h, yes)`: before (False) or after (True) the accident of this shot: the whole body, or the body without the part that is now a loose object
- `man(lost=(), lose=None)`: lost: what is missing already. lose: what goes in this shot ('armL', ..., or 'body': only the head is left); see gone()
- `drop(h, k)`: without this part
- `freeze(h, k, at=None, name='piece')`: one loose object out of part k (or several), in its pose right now; its origin is at the point `at` (world)

## market

[`films/not-beans/film/market.py`](films/not-beans/film/market.py) (in 2 films)

market.py : inside Mane Street Market, for Not Beans. The checkout (front) and the bean aisle (aisle). Metres. The counter runs along X. The cashier stands at y=+1.3 and faces -Y, customers stand at y=-.55, the street doors are at y=YD. Every can of beans has black and white stripes, like somebody we know.

- `picture(name, w, h, draw)`
- `imat(name, png, rough=0.45, emit=0.0, coat=0.0)`
- `board(name, w, h, m, parent=None, two=False)`: flat picture that faces -Y, its middle at the origin
- `mid(d, xy, s, f, fill)`
- `screen(k)`
- `tagpic(k)`
- `always(at=(0.62, 2.05, 2.5), w=1.75)`
- `can(at, turn=0, k=1.0, parent=None)`: one can of beans. All cans share their meshes
- `cans(P, k=1.0)`: many at once: P = (x,y,z,turn)
- `gondola(x0, x1, y, face, seed, z0=0.16, top=2.3, gap=())`: shelves of goods along X; face -1 looks at -Y
- `shell(y0, y1, x0=-9, x1=9)`
- `lamps(x0, x1, y0, y1, nx, ny, watts=150, on=None, col=(1, 0.965, 0.9))`: rows of flat ceiling lamps. Returns (object, light) pairs, row by row
- `world(col=(1, 0.97, 0.93), s=0.17)`
- `hang(txt, at, w, h=0.44, col=(0.035, 0.22, 0.13), size=0.24, ink=(1, 0.96, 0.86))`
- class `Till(at=(0, 0), scr='idle', self_=False)`, methods show: the counter: a belt that can run, the red eye of the scanner, the screen, and the lane light
- `front(res, spp, scr='idle', pyr=True, sun=1.0, night=False, doors=0.0)`: the checkout. Returns a dict with the till, the self checkout, the doors and the gate posts
- `pyramid(at, n=6, k=1.12)`
- `aisle(res, spp, tag='full', on=None, gone=False, day=1.0, filled=False)`: the bean aisle. The shelves face -Y, their front edge is at y=0. on = brightness of each of the 4 rows of lamps
- `opener(k=None)`: an electric can opener that somebody can hold in their teeth. Origin at the handle, working end along +X
- `padlock(k=1.0)`: a big brass padlock. Origin at the bottom, faces -Y. Returns (root, shackle)
- `padtag(e, k=1.0)`: the shop's yellow label on a padlock: it hangs off the front
- `locks(res, spp)`: the padlock department: a wall of them on hooks, y=0 is the wall and it faces -Y
- `rug(png='rug_persian')`
- `ghost(h=2.05, r0=0.2, r1=0.47, seed=3, n=120, m=54, top=0.42)`: a rug thrown over somebody: the rug's middle is on his head, it falls in folds to the floor. Base at z=0
- `paperbag(w=0.86, d=0.7, h=1.0)`: a giant paper bag, open at the top. Origin at the middle of its floor

## master

[`films/i-dont-know/film/master.py`](films/i-dont-know/film/master.py) (in 6 films)

master.py : what every song mix ends with: voices made clear, the words on top, one loudness (-14 LUFS), and a table of how far the words stand above everything else.

- `presence(v)`
- `singer(k)`
- `squash(v, th=0.1, r=0.45)`
- `each(b, f)`
- `dull(b, f)`
- `env(b, w)`
- `loudness(p)`
- `master(path, band, vox, kb=0.55, quiet=())`: band: the music (N,2). vox: the singers. fx, mu, vo, loud: from sound.py. quiet: (second, second) where there must be nothing at all but what is in vo

## mel

[`films/dry-clean-only/film/mel.py`](films/dry-clean-only/film/mel.py) (in 32 films)

Melikoi, the raw blue shrimp who is jealous of Shrimp, and what he brings: spaghetti eye beams, his shrine office, a business card, sunglasses, a ball of noodles in mid-air.

- `tag()`: the shop's price tag, still on its string. Origin where the string is tied, hangs down -Z, faces -Y
- `hat(at=(0, 0, 0))`: his fedora, tag and all
- `melikoi()`
- `glow(m, k, col=(1.0, 0.2, 0.008))`
- `emit(name, col, k)`
- `eyes(a, t)`
- `lerp(k, t)`
- `hot()`
- class `Skin(shape, rad, m, sides=6, sauce=-0.1)`, methods put: moving noodles: fn(t) gives an (n,k,3) array, or None when there is nothing to see
- class `Beams(path, t0, t1, speed=16.0, light=60)`, methods tick: two eye beams: a white-hot core each, with glowing noodles twisting round it. path(t) -> two lists of points. grow: seconds from first light to arrival, tail: seconds to fade out at t1
- class `Ball(c, R, t0, t1, n=300, k=44, seed=2)`, methods at, tick, points: noodles winding themselves into a ball in mid-air. R(t) the radius, until t1 when it lets go
- `shades()`: sunglasses in head space, origin at the collar like his head
- `headm(a, t)`
- `shade_off(t, g)`: how far the sunglasses still are from his face, in head space
- `shade_hand(g)`
- `card()`: his business card. Lies in XZ, faces -Y
- `picture(f, at, w, h, face='-Y', crop=(0, 0, 1, 1), tilt=0.0)`: a framed photograph. crop: x0,y0,x1,y1 of the picture, y up
- `lair(door=None, open_=True)`

## merge

[`films/shrimp-dance/film/merge.py`](films/shrimp-dance/film/merge.py) (in 1 films)

merge.py : the singers made one at a time (song.py FOLDER c) put together: out/song.npz and words.json


## mix3

[`films/dry-clean-only/film/mix3.py`](films/dry-clean-only/film/mix3.py) (in 7 films)

AD=mel|din|sho mix3.py OUT.wav : the sound of one Volume 3 commercial. Everything is made here except the voices. The tools (thuds, wet sounds, the gun, the room, the final levels) come from the Dennis commercial's mix.py. buses: vo voices, fx what goes under a line, pt short hits that stay loud under a line, mu music, am the room

- `put(b, a, t, g=1.0, pan=0.0)`
- `fade(a, i=0.004, o=0.05)`
- `sos(x, f, k)`
- `line(p)`
- `thud(b, t, g=0.5, f=60, p=0.0)`
- `slap(b, t, g=0.5, p=0.0)`
- `wet(b, t, g=0.4, n=6, p=0.0, r=1.0, sp=0.05)`
- `whoosh(b, t, d=0.35, g=0.3, p=0.0, up=False)`
- `bang(t, g=1.0, p=0.2)`
- `cock(t, g=0.42, p=0.3)`
- `zap(t, d=0.42, g=0.5, p=0.0)`: two eye beams: a falling buzz that sizzles
- `hum(t, d, g=0.18, p=0.0)`
- `slump(t, g=1.0, p=0.0, big=1.0)`
- `flop(t, g=0.3, p=0.0)`
- `ding(t, f=2093.0, g=0.3, p=0.0, d=1.3, b=None)`
- `step_(b, t, g=0.2, p=0.0)`
- `boing(t, f=180, g=0.25, p=0.0)`
- `pluck(t, d, m, g=0.2, p=0.0, br=0.5, b=None)`: a string: a burst of noise in a loop
- `twang(t, d, m, g=0.2, p=0.0)`
- `bass(t, d, m, g=0.3)`
- `kick_(t, g=0.5)`
- `clap(t, g=0.2)`
- `hat(t, g=0.06, d=0.04)`
- `brush(t, g=0.06)`
- `brass(t, d, m, g=0.06, p=0.0)`
- `epiano(t, d, m, g=0.06, p=0.0)`
- `violin(t, d, m, g=0.05, p=0.0, to=None)`
- `box(t, m, g=0.07, p=0.0)`
- `chord3(t, ms, g, d, ins)`
- `room(x, d=0.35, w=0.1)`
- `limit(x, c)`
- `lufs(p)`

## mocap

[`films/dry-clean-only/film/mocap.py`](films/dry-clean-only/film/mocap.py) (in 69 films)

Real motion capture (CMU library, BVH) for the project's MakeHuman/Mixamo rig. Clip(path) reads a file. World axes: Z up, metres, the T-pose faces -Y (like the rig). Clip.sample(t) -> (hips position, {joint: 3x3 world rotation relative to the T-pose}).

- class `Clip(path)`, methods sample
- `clip(name)`

## mortgage

[`films/a-regular-guy/film/mortgage.py`](films/a-regular-guy/film/mortgage.py) (in 2 films)

The set of AN ARM AND A LEG: Pancake Man's little blue house (it moves), the lawn, the hole and its water, the rate board, Nelson's table, the giant spatula, and the kitchen seen from inside (it turns). Metres; +X right, +Y away from the camera, Z up. The house stands at (0,4.8,0) with its front door at y=3, facing -Y.

- `pick(o, p)`
- `jug(M=None)`
- `candle()`
- `glass()`
- `rose()`
- `fork_big()`
- `table(level=0, wet=False)`: Nelson's garden table. It gets a little nicer every time we look: 0 plate, 1 syrup, 2 candle, 3 wine, 4 rose
- `fence()`
- `patch(x0, x1, y0, y1, z, m, name='g')`
- `ground(state)`: state: 'house' = the house stands there, 'dirt' = it has just left, 'hole' = water where it was
- `house()`: everything hangs on one empty, so key the empty. its child 'leaf' is the door (turn it round Z), KNOB its handle in house coordinates
- `board(at=(-3.75, -0.55, 0), turn=18)`: the rate board: three numbers on cards that spin round a rod, like at a petrol station. b.card(t0,a,b) -> object to key about X
- `card(b, front, back, ax=1.25)`: a big number card on the board's rod; front shows at angle 0, back at 180 degrees
- `spatula()`: a spatula for turning houses. Origin where the blade meets the handle, blade along +X, handle along -X and up
- class `Water(amp=lambda t: 0.03, z=-0.1, off=None)`, methods set: the pond in the hole; amp(t) how rough
- `ico()`
- `drops_mat()`
- class `Spray(p0, v0, t0, size, m=None, g=9.8, floor=None, life=9.0, drag=0.0, stretch=0.0, name='spray')`, methods set: drops thrown from src(k) at times t0(k); all numpy. p0,v0: (n,3), t0: (n,), size (n,)
- class `Crown(at, t0, r0=2.6, v=2.2, h=2.6, dur=1.1, sy=0.85)`, methods set: the sheet of water that stands up round a big splash
- `dust(at, t0, n=260, R=3.2, seed=1, col=(0.62, 0.5, 0.36), vz=2.2)`
- `sign(lines=('FOR SALE', 'AN ARM', 'AND A LEG'))`
- `out(q, state='house', H=None, level=0, rate=('4%', '9%'), spp=3, brd=True, res=(960, 540))`
- `fish_scatter(n, seed=2, box_=((-1.6, -1.2, -1.1), (1.6, 1.5, 1.2)), mk=None)`
- `kitchen(wet=True)`: one room on one empty, which can be turned. Open towards the camera. The window is in the back wall
- `lamp()`: hangs from (0,0,0)
- `inside(q, spp=3, res=(960, 540), wet=True)`

## mortgage_acts

[`films/a-regular-guy/film/mortgage_acts.py`](films/a-regular-guy/film/mortgage_acts.py) (in 2 films)

AN ARM AND A LEG: the staging, one function per shot. Each builds who and what is in the shot and returns the camera.

- `H(at, dir=(0, 1, 0.2), palm=(-1, 0, 0), grip=20, w=1.0, pole=(0.7, -0.3, -0.8), **k)`
- `hands(**Q_)`: places relative to the chest: x outwards, y forwards, z up; or world=1
- `both(a, b)`: hands of a, with those of b on top
- `lean(k=0.0, z=0.0, p=0.0, s=0.8)`
- `actor(R, w, h, mo=STAND, at=(0, 0), yaw=0, world=None, tl=None, **k)`
- `finish(R, w, a, fr=None)`
- `pancake(R, mo=STAND, mug=None, swing=0.03, parts=(), bites=(), **k)`
- `loc(a, t)`: his own space: x to his left, -y in front, z up from the floor he stands on
- `held(R, o, a, hand, M=Matrix(), s=1.0)`
- `gold(R, lost=(), lose=None, cut=None, mo=STAND, tilt=None, **k)`
- `part(k, h_=STIFF)`: one loose part of Gold Suit Man, as an object with its cut end at the origin and its length down -Z
- `sit(t, s, G, P)`
- `fork_at(tip, dr, w=1.0, n=(0, 0, -1))`: right hand holding the fork so that its points are at tip(t), pointing along dr(t)
- `nelson(R, seat=True, fork=True, bib=False, wet=False, **k)`
- `napkin(h, R, show=None)`: a white napkin tied round his neck, lying on the shirt
- `LK(p, w=0.9)`
- `Cam(at, look, lens, focus, fstop=8.0, **k)`
- `door(R, h, a)`
- `move(R, h, M)`
- `spin(R, c, k)`
- `bob(t, p=0.0)`
- `S01(R)`
- `S02(R)`
- `S03(R)`
- `S04(R)`
- `S05(R)`
- `up(t, t0=1.35, a=2.4, z1=99)`
- `hang(H_, kick=1.0, sway=1.0, hand='R')`: dangling by one hand from the door knob; H_(t) is the house
- `S06(R)`
- `falling(R, HM, t0, n=46)`: earth dropping from under the house as it goes up
- `S07(R)`
- `S08(R)`
- `S09(R)`
- `S10(R)`
- `bubbles(at, t0, n=30, v=0.35, seed=2, sz=0.05, spread=0.5, life=1.6, flat=True)`: bubbles that sit on the water for a while
- `fish(seed)`
- `S11(R)`
- `soak(R, a)`: weed on his head, drops off the end of his nose and the table
- `water_in(R, n=70, seed=1, up_=lambda t: V((0, 0, 1)))`: bubbles going up through the kitchen
- `murk(R)`
- `swim(R, L, W=lambda t: Matrix())`
- `S12(R)`
- `S13(R)`
- `S14(R)`
- `flip(t, t0=0.55, t1=2.45, top=5.6)`: the house from the pond, once over, to its roof in the hole
- `S15(R)`
- `S16(R)`
- `S17(R)`
- `upside(R, level=2, brd=False, rate=('0%', '9%'), open_=100, HM=None)`
- `S18(R)`
- `S19(R)`
- `bottle()`
- `S20(R)`
- `hammer()`
- `signs(R)`
- `S21(R)`
- `stem(R, a, arm_=None, leg_=None, W=lambda t: 1.0)`: the arm (hand up) and the leg (shoe up) in his two arms, like a big bunch of flowers
- `S22(R)`
- `S23(R)`
- `S24(R)`
- `S25(R)`
- `S26(R)`
- `S27(R)`
- `S28(R)`

## moth

[`films/dry-clean-only/film/moth.py`](films/dry-clean-only/film/moth.py) (in 38 films)

Dennis, the moth lawyer: a suit on the project's human rig, with a furry moth head that talks, chews and blinks, big amber eyes, feather antennae and wings.

- `unit(q)`: tangent-plane coordinates around the mouth -> direction
- `surf(th, ph, c, kw, depth=None)`
- `dish(d)`: how far fur thins around the eyes
- `furmat(name='MothFur', dark=(0.2, 0.105, 0.05), light=(0.8, 0.66, 0.46))`
- `tone(d)`
- `setattr_(me, n, v)`
- `meshob(h, name, P, F, m, bone, shapes=None, tn=None, smooth=True, sub=0)`
- `blades(root, dirn, L, w, bend, rg)`: flat tapering hairs; returns verts (n,5,3) offsets from the root and faces
- `head(h, c, light)`
- `eye_mat()`
- `eyes(h, c)`
- `antennae(h, c)`
- `ruff(h, light)`
- `outline(a)`
- `wing_color(x, z, r, rmax, a)`
- `wing_mesh(sx)`
- class `Wings(h)`, methods at: fold: 0 spread .. 1 hanging down his back; flap: angle in degrees, forward positive
- `dennis(light=False, suit=None)`

## motion

[`films/dry-clean-only/film/motion.py`](films/dry-clean-only/film/motion.py) (in 75 films)

Hand-written human motion: foot-planted walking, stopping, looking, blinking, breathing.

- `rot(axis, deg)`
- `smooth(x)`
- `curve(keys, t)`: keys = [[time, value], ...] eased between keys; value may be a list.
- `frame(d, side)`
- class `Walker(rig, act, ground)`, methods s, v, foot, pose, bake, to_local

## moves

[`films/farty-boys-promo/film/moves.py`](films/farty-boys-promo/film/moves.py) (in 2 films)

moves.py : dance steps for Actor(dance=...). A step is a function of time that says where the hips, the pelvis, the chest and the feet are (see Actor._dance). 120 beats a minute, so a beat is 12 pictures. b counts beats; a shot that starts on a beat starts at b=0.

- `tri(x)`
- `bump(b, k=3.0)`
- `ease(t, t0, d=0.35)`
- `blend(x, y, u)`: from pose x to pose y
- `switch(*k, d=0.3)`: [(time, step), ...]
- `stand(t)`
- `nod(t, k=1.0)`: he is not dancing. His knees are
- `sway(t, k=1.0, ph=0)`
- `step(t, ph=0, k=1.0)`: step, touch, step, touch, with a lot of hip
- `twerk(t, rate=2.0, ph=0, k=1.0, low=0.33, turn=0.0)`: hands on the knees, back flat, and then the part he will deny. rate: bounces in a beat
- `shimmy(t, ph=0)`: the same thing from side to side
- `pump(t, ph=0)`
- `tap(t)`: one shoe
- `tap2(t)`
- `bumps(at, s=1)`: one hip, thrown out at each of these seconds, left and right in turn
- `held(f, t0)`
- `H(at, dir=(0, 1, 0.2), palm=(-1, 0, 0), grip=20, pole=(0.7, -0.3, -0.8), **k)`
- `on_knees(t, a)`: both hands on the knees, wherever they are
- `crossed(t, a)`: arms folded. This is police business
- `roof(ph=0, k=1.0)`: raise it
- `swing(ph=0)`: elbows bent, one fist, then the other
- `mouthcover(t, a)`: that did not come from him
- `point(ph=0)`: Saturday night: a finger to the sky and a hand on the belt
- `arms(*k, d=0.3)`: [(time, arms), ...] one after another

## mug

[`films/i-dont-know/film/mug.py`](films/i-dont-know/film/mug.py) (in 2 films)

mug.py : the Snail's photograph for the WANTED poster, once, into t/mug.png


## nana

[`films/dry-clean-only/film/nana.py`](films/dry-clean-only/film/nana.py) (in 35 films)

Nana Suplex, a very small grandma who wrestles, and Todd from returns.

- class `Small()`: the same person, shrunk, with a head that did not shrink as much
- `loop(h, z, m, hgt, pad, name, bone, cx=0.0, cy=None, rx=0.14, parts=None, win=0.02)`: a band round whatever is at this height
- `belt(h, z, pad=0.016)`
- `onepiece(h)`: the skin between top and tights becomes the same shiny cloth
- `nana()`
- `todd()`
- `slime(h, cut=0.515, face=0.08)`: green smoothie all over somebody
- `purse()`: a black patent handbag with a gold clasp; the origin is the top of the handle

## noir

[`films/dry-clean-only/film/noir.py`](films/dry-clean-only/film/noir.py) (in 35 films)

Places and things for AL DENTE: a wet night street, Shrimp's office, the chief's office, a rotary phone, the client, pearls, a badge, a fork, muzzle flashes.

- `spot(at, to, watts, deg=50, col=(1, 1, 1), soft=0.05, blend=0.35)`
- `point(at, watts, col, soft=0.1)`
- `night(col=(0.01, 0.016, 0.036), k=1.0)`
- `pick(n, want, off, at, turn=0, scale=1.0, tilt=0)`: some of the parts of an asset, moved by off first. Returns the objects
- `hydrant(at)`
- `neon(s, at, size, col, power=9, rot=(90, 0, 0))`
- `wetten(m, lo=0.1, hi=0.42, scale=0.9)`
- `street(res, spp, hyd=True)`
- `blind_window(y0, y1, z0, z1, m, x=X0)`
- `office(chief=False, open_=True, lamp=True, door=0.0, bright=1.0)`: open_: the +X wall is left out, for a camera standing there
- `lamp(at)`
- `fern(at)`
- `phone(at, turn=0)`: a black rotary telephone. Returns the parts; the last one is the handset
- `cord(a, b, m=None)`
- `beads(R=(0.075, 0.066), n=30, r=0.0062, sag=0.0, m=None)`
- `client()`
- `badge()`
- `fork()`
- `star()`: the flame at the muzzle, pointing along -Y
- `mirror(at, turn, k=1.95)`: a gilt mirror whose glass is real. Hangs with its back on the wall
- `card(res, spp)`: the end card: AL DENTE in noodles, on a checked tablecloth

## noise

[`films/dry-clean-only/film/noise.py`](films/dry-clean-only/film/noise.py) (in 29 films)

NOISE COMPLAINT: the people who were (or looked) too loud, the one-man band, two cops and their car, the library, papers, notebook, cricket, loading the revolver. MAKE[letter](d) builds a person; b bongos, c chips, l librarian, q mime, u loud look, h loud shirt, p bread, e elbows, k j cops, n the noisy man.

- `joined(L, name)`
- `man(eth, old, weight, skin, hair, garment, col, eyes='eyes_brown.png', brow='eyebrows_eyebrow003', extra={}, b_={}, shoes=(0.015, 0.015, 0.017), muscle='average', fem=False, shoe='shoes_shoes01')`: col: a colour, or a material function of the garment
- `zoned(top, low, waist=1.0)`: garment material: a pattern above the waist, plain below. top(tree, rest vector socket) returns a colour socket
- `stripes(t, v, q)`
- `hawaii(t, v, q)`: hibiscus, pineapple yellow and a blue that can be heard
- `tiedye(t, v, q)`
- `bongoman()`
- `chips()`
- `librarian()`
- `mime()`
- `beret()`
- `loudlook()`
- `loudshirt()`
- `bread()`
- `elbows()`
- `hecop()`
- `shhh(col)`: the kit's T-shirt with this film's own print, gen/shirt_shhh_dye.jpg
- `noisy()`
- `bongos(at)`: a pair on a stand, skins at 1.0 m
- `chipbag()`
- `chip()`
- `baguette()`
- `stick()`
- `keepers(n)`: what is left on top of the spaghetti
- `stack(at, H=1.02, n=170)`: complaints
- `page(name, W, H, draw, paper=(240, 234, 216))`
- `sheetobj(m, w, h)`
- `form()`
- `book()`: his book. It is a book
- `cricket(at)`
- `loading(g, fr, T, key, M, k)`: k=dict(t0 first bullet, step, shut). M(t) is the gun; g the cylinder
- `palmful(A, fr, T, key)`: lint, a button, one noodle
- `library()`
- `cruiser()`: front towards -Y
- `police(fr, at=(-3.0, -5.2), yaw=78, watts=1.0)`
- `beat(t, f=6.1, p=0.0)`
- class `Band(amp, fr, T)`, methods tick: amp(t): 0 silent and still .. 1 as loud as it goes
- `glow(fr, T, amp)`: what the show throws on the faces of people who look at it
- `extras(shot, A, fr, T, TICK, key, hide, THING)`

## noodle

[`films/one-bomb/film/noodle.py`](films/one-bomb/film/noodle.py) (in 10 films)

Pasta that used to be something else: the tongue's droop, the sword's droop, the noodle on the dealer's lip, the noodles in the wallet.

- `pasta()`
- `tubes(o, L, r, n=6)`
- `ob(name='runnerNoodles')`
- `split_blade(ka, t0, fr, T, hide)`: the steel leaves the sword at t0; grip and guard stay
- class `Droop(grip, t0, n=17, L=0.8, off=99)`, methods tick
- `sagging(P, u, lash, a, b)`: the stretched tongue, once it is only a noodle, sags in the middle
- class `Limp(at, off)`, methods tick: one long noodle hanging from a lip
- class `Purse(at, t0)`, methods tick: noodles that come out of an opened wallet

## noon

[`films/dry-clean-only/film/noon.py`](films/dry-clean-only/film/noon.py) (in 16 films)

Mr. Noon, who has a clock for a head, and Doreen, whose hair is a beehive. Also the bowl, the spoon, the pie, the flip clock and the ketchup. N=Noon(person); every picture: N.pose(f, M, minutes, ...) where M carries rest space to the world with the head bone.

- `txt(s, at, size, m, rot=(90, 0, 0), depth=0.0, font=SERIF, align='CENTER')`
- `par(o, e)`
- `flat(name, pts, d, m, e=None)`: a flat shape in X/Z, thickness d along Y, with a small bevel
- `face_mat()`: old enamel, yellowed towards the rim, with fine cracks
- `lipshape(w, o, lift, n=40)`
- class `Noon(h, O)`, methods key, pose
- `man()`
- `spoon()`: soup spoon: origin where he holds it, bowl of the spoon along +Z
- `bowl()`
- `steam(n=5, seed=1)`: soft ribbons over the bowl; pose with .key(f, t)
- `hive(h)`: a beehive. Straw rope, a door, tenants
- class `Bee(i)`, methods key
- `doreen()`
- `apron(h, G)`: white bib apron with a scalloped edge and a name
- class `Flip(at)`, methods half, show: a big flip clock. Origin at its middle, faces +Y (the customers)
- `signs(M)`: what the wall says, in plain sight
- `pie(e, gone)`: a slice of cherry pie on a plate; gone 0..1: how much of it has been eaten, from the tip
- `glob(m, seed=3)`: ketchup in mid air: a long drop with a tail

## nug

[`films/business-meh/film/nug.py`](films/business-meh/film/nug.py) (in 2 films)

Nug the nugget and Fry the french fry: one skin with a mouth cut into it (shape keys), ball eyes with lids, crumb brows, rubber-hose limbs. Fronts face -Y, origin at the bottom of the body.

- `crust(name, cols, crumb=1.0)`: fried coating: dark in the dips, pale on the crumbs, a little oil
- `nugskin()`
- `fryskin()`
- `sup(th, a, b, n)`
- class `NugS()`, methods xyz, noise
- class `FryS()`, methods xyz, noise
- `hose(who)`
- class `Critter(S, skin, limb, who)`, methods teeth, salt, eyes, blob, limb, reach, pose
- class `Nug()`, methods limbs
- class `Fry()`, methods arms
- `plain(seed, m=None)`: a nugget that is only a nugget

## office

[`films/off-the-table/film/office.py`](films/off-the-table/film/office.py) (in 3 films)

Business Meh's corner office, the boardroom, and all the food.

- `noisemat(name, c0, c1, sc, rough=0.5, stretch=(1, 1, 1), bump=0, **k)`
- `pal()`
- `world(rot=0, s=1.0)`
- `chart(M, at, yaw, w=1.1, h=0.75, word='MEH', line='flat', title='PROFITS')`: a graph in a frame
- `shell(M, win=True)`
- `lights()`
- `plate_name(M, at, yaw=0)`
- `desk(M, x=1.05, y0=-0.62, y1=0.22, name=True)`
- `chair(M, at, yaw=0, k=1.0)`
- `table(M, x0=-2.6, x1=2.6, y0=-0.62, y1=0.62)`
- `root(n)`
- `into(e, L)`
- `sandwich()`: two triangles of tuna on white, on a plate; the long edges face -Y
- `bitten()`
- `fishplate()`
- `ham(plat=True)`: the ham, bone along +X, about a foot long
- `platter()`
- `wallet()`
- `asset_(n, k)`
- `burger()`

## oldcast

[`films/dry-clean-only/film/oldcast.py`](films/dry-clean-only/film/oldcast.py) (in 62 films)

The clown and the manhole man. Both start from the same CC0 human data as the first film.

- class `Actor(cfg)`, methods chin, weld: Human whose teeth and tongue follow the jaw, with a rest-position attribute for procedural cloth
- `rest_attr(ob)`
- `uv_positions(h, size)`: world position of every texel of the face, by rasterising the head's triangles in UV space
- `landmarks(h)`
- `greasepaint(h)`
- `curls(center, rad, n, keep, seed, col, name, T=22, size=1.0)`: a wig: hundreds of little corkscrew curls on a shell
- `sphere(at, r, m, name, seg=24, scale=(1, 1, 1), noise=0, seed=0)`
- `suit_material()`: two-tone polka-dot clown suit, coloured by position on the body so the dots stay put
- `ruff(center, r0, r1, m, name, waves=17, layers=3)`
- `shoe(h, side, m, sole)`: an enormous round-toed clown shoe
- `clown(light=False)`
- `strands(roots, name, col, w=0.0007)`
- class `Snake()`, methods sweep
- `landmarks_z(h)`

## omfx

[`films/hold-the-pastrami/film/omfx.py`](films/hold-the-pastrami/film/omfx.py) (in 1 films)

Fight effects: gunfire, bullets sliced into sushi, glowing knife arcs, shock rings, the sushi tornado.

- `glow(name, col, power, fade=False)`: light only, no surface; with fade the 'a' vertex colour sets how solid it is
- `only(o, f)`
- `sheet(name, P, A, m)`: a strip from rows of points P[i][j] with strengths A[i][j]
- `arcs(d, fr, T, chef)`: light left behind by the blade
- `aim(a, t)`
- `guns(d, fr, T, chef, team, rifle)`: eight rifles fire; every bullet meets the knife and leaves as sushi
- `ring(d, fr, T)`: a flat shock wave: centre, start, size, and the direction it faces
- `tornado(d, fr, T)`: sushi, splinters and streaks of light circling a point
- `extra(shot, fr, T, chef, team, key, rifle)`

## opinion

[`films/dry-clean-only/film/opinion.py`](films/dry-clean-only/film/opinion.py) (in 31 films)

SECOND OPINION: the wife in her bowl, Salandra, the experts, the hot dog vendor, and the places they work. Bowl(): a mixing bowl of spaghetti with a red hat and pearls, one empty to move. MAKE[letter]() builds a person. clinic, theatre, hall, couch, lab, pad, space, cart: the sets.

- `M_(n, *a, **k)`
- `steel()`
- `catch(fn)`: run fn and return the objects it made
- `group(objs, name='grp')`
- `bowl(hat=True, noodles=True, pearls=True, chute=False)`: origin at the foot of the bowl. Rim at z=.12, r=.17
- `salandra()`
- `man(eth, old, weight, skin, hair, garment, col, eyes='eyes_brown.png', brow='eyebrows_eyebrow003', extra={}, b_={}, shoes=(0.015, 0.015, 0.017), muscle='average', fem=False, **k)`
- `chest(h, x, z, w=0.03)`
- `steth(h, hang=True)`: round the neck, both ends on the chest
- `face_r(h, z)`
- `mask(h, down=False, col=(0.45, 0.68, 0.72))`: a surgeon's paper mask, over the nose or pulled down under the chin
- `scrubcap(h, col)`
- `doctor()`
- `surgeon(down=False)`
- `nurse()`
- `second()`
- `shrink()`
- `rocket()`
- `vendor()`
- `scalpel()`
- `grater()`
- `cheese()`
- `tongs()`
- `mustard()`
- `ketchup()`
- `hotdog()`: along X, open side up
- `notepad()`
- class `Tube(a, to)`, methods tick: the stethoscope in use: from his ears to a place that moves
- `shell(wall, floor, x0=-2.8, x1=2.8, y1=2.4, hh=3.0, low=None, left=True, right=False)`
- `tiles(name, a, b, sx=6.0, sz=6.0, line=0.035)`: square tiles in two tones with grout, for walls (x+y, z)
- `frame(at, w, h, lines, m=None, paper=(0.82, 0.8, 0.72))`: something framed on the back wall: lines=[(text,size,dz)]
- `clinic()`
- `orlamp(at, col=(1, 0.97, 0.9), w=260)`
- `theatre(lampz=2.18)`
- class `Pulse(at, w, flat=False)`, methods tick: the green line on a heart monitor; stops[] are times of beats
- `monitor(at, w, turn=0, flat=False)`
- `hall()`: outside the operating theatre
- `ward()`: a very small hospital bed. The patient is a meatball
- `couch()`
- `boardimg()`
- `picture(name, path, x0, x1, z0, z1, y, rough=0.8, emit=0.0)`
- `lab()`
- `toyrocket(k=1.0, porthole=True)`
- `pad(day=False)`: the launch site at dusk, or the morning after
- `sunup()`
- `gantry()`
- class `Plume(fn)`, methods tick: fire under the rocket. fn(t) -> (nozzle point, strength 0..1)
- class `Cloud(puffs, col=(0.8, 0.74, 0.7), drag=1.6)`, methods tick: rolling launch smoke: puffs[i]=(birth, start, velocity, size)
- `space()`
- class `Drift(n=46, k=44, seed=3)`, methods tick: noodles leaving the bowl, weightless
- class `Slurp(a, bw, t0, t1)`, methods tick: one noodle, from the bowl into his mouth
- `chute()`: a small red and white parachute; hangs its load at the origin
- `cart()`

## ox

[`films/the-bowl/bowl/ox.py`](films/the-bowl/bowl/ox.py) (in 2 films)

The ox. Mesh and joint weights: animaJS bull (MIT, maxliebscher). The walk, stand and head moves are written here.

- `T(p)`
- `Rz(a, p=(0, 0, 0))`
- `Ry(a, p=(0, 0, 0))`
- `Rx(a, p=(0, 0, 0))`
- `seg(a, b, A, B)`
- `pose(ph=0.0, walk=1.0, neck=0.0, head=0.0, yaw=0.0, tail=0.0, jaw=0.0, ear=0.0, t=0.0, bob=0.0)`: 38 bone transforms in the file frame. ph = stride phase, walk = 0 stand .. 1 walk; angles in degrees
- `ours(M)`
- `coat()`
- class `Ox()`, methods go

## pancakeman

[`films/a-regular-guy/film/pancakeman.py`](films/a-regular-guy/film/pancakeman.py) (in 9 films)

The pancake man: a stack of pancakes for a body, a big sweaty human face, human arms and legs, briefs, socks, a tie. He can be bitten (pieces out of any pancake) and pancakes can be pulled out of him, which makes him shorter.

- class `Cake()`
- `goldskin(h)`
- `make()`
- `leghair(h, v, cz, n=2600)`
- `mats()`
- `disc(k, T, z0, bites=(), M=None, R=R0, seed=None)`: bites: (angle in degrees, 0 = front, 90 = his left; depth; radius of the bite)
- `chunk(M, T, seed=1)`: what comes away on the fork
- `tie()`
- `butter()`: a pat of butter worn as hair, syrup running down over the forehead
- `goo(ms, col, rough, keys, frames, T, scale=9.0, seed=0.0, metal=0)`: covers him in something, from the top down. keys: amount 0..1 over time
- `emp(n)`
- `into(e, L)`
- `mackerel(seed=0)`
- `plunger()`
- `cone()`
- `tyre()`
- `hive()`
- `bee()`
- `bucket()`
- `squeeze(col, name)`
- `shovel()`
- `lump(col, rough, seed=0, n=10, name='lump')`: a falling dollop: blobs in one mesh
- class `Stack(h, d)`, methods fall, drop, post, wob, sq, scb, frame, mouthw, rim, local
- `mug()`
- `drip()`

## party

[`films/farty-boys-promo/film/party.py`](films/farty-boys-promo/film/party.py) (in 1 films)

The Farty Boys' car, and the tower that shows how high it bounces. The car goes where shot['ride'] says, and everybody in it goes along. ride=dict(at=(x,y), yaw=degrees, path=t->(height, nose up in degrees, lean in degrees, how far the springs are pressed 0..1))

- `rest(k)`
- `frame(k, t)`: where the car is at t, without its wheels
- `seat(k, d)`: turns d['seat']=(left, back, height, turn) into an Actor's at, yaw, z and fling
- class `Car()`, methods build: pink, no roof, front towards -Y. The exhaust is a tuba
- `put_car(shot, fr, T, key)`
- `windows(name, n, m, seed, lit=0.38)`: a picture of n by m windows, some of them awake
- `facade(name, x0, x1, y, z0, z1, seed, power=1.6, lit=0.38, facing=-1, wx=2.0)`
- `moon(at, r=6.0)`
- `tower(x0=-6.0, x1=7.0, cx=-2.6, big=2.2)`
- `skyline(seed=4, y0=-34, facing=1, z=0, n=26, far=70, hh=(22, 56))`: dark buildings with people still up
- `ledge()`: the twentieth floor, from the outside: a parapet and a bit of gravel

## pasta

[`films/dry-clean-only/film/pasta.py`](films/dry-clean-only/film/pasta.py) (in 15 films)

FRESH PASTA: young Melikoi, his mom, the school photographer and the janitor; the kitchen, picture day, the fridge photo. MAKE[letter](d) builds a person; m Melikoi aged seven (or Mom, with who='mom', when she is the one whose eyes glow), o Mom, p the photographer, j the janitor.

- `joined(L, name)`
- `kid()`: Melikoi at seven: the raw blue shrimp head on a small boy in his picture-day suit and bow tie
- `mom(own_eyes=True)`: his mom: a raw blue shrimp too, in a yellow cardigan suit. own_eyes: her eyes get their own material, so they do not glow with his
- `photographer()`
- `janitor()`
- `make_m(d)`
- `window(x0, x1, z0, z1, y, sky, night=False)`
- `cereal(at, z)`: a bowl of little cereal rings. Returns (bowl, rings)
- `lunchbox(at, z, yaw=0.0)`
- `fridge(photo=None)`
- `kitchen(evening=False)`
- `tripod(at, h=1.0)`
- `birdie()`: a rubber birdie on a stick, the kind photographers squeak
- `mop()`
- `bucket(at)`
- `gym()`
- `card(res, spp)`

## paws

[`films/mess-him-up/film/paws.py`](films/mess-him-up/film/paws.py) (in 2 films)

Spaghetti Hands: a concert pianist in tails whose hands are spaghetti. man(hands=False) -> Folk, cut off at the cuffs (hands=True keeps his real ones). Paw(actor,'Left',...) : one spaghetti hand. Five limp fingers of noodles hang from the cuff and are simulated; pose(t) can take over and make a hand of any size out of them. Call .tick(t).

- `man(hands=False, only=False)`: only: nothing but two bare forearms, to stick out of a pile
- `cuffs(h, hands)`
- `eveningwear(s, name, meta)`
- `tails(h)`: the two long tails of a tailcoat
- class `Skin(n, k, rad, sides, sauce, name)`, methods set
- `frames(X)`: frames that do not twist along curves X (g,k,3) -> T,A,B
- `core_mat()`
- class `Paw(a, S, L=0.46, R=0.0165, m=17, rad=0.0046, floor=0.0, pose=None, w=None, rr=None, solids=(), t1=6.0, seed=1, meat=True, grow=None, hide=None, balls=True, wind=0.0, nr=None, jolt=None, cols=(), damp=0.988)`, methods base, roots, sim, guide, noodles, tick: L finger length, R finger radius, m noodles a finger. pose(t)->(5,K,3) with weight w(t). solids: [(lo,hi)] boxes the noodles lie on. grow(t) scales radius and length
- `bez(a, b, c, d, n)`
- `big_hand(root, rd, O, d, n, S, curl=0.3, rope=10, wob=0.0, left=1)`: a hand of size S (palm width about .7 S) at wrist O, fingers along d, palm facing n, on a rope of noodles that leaves the cuff `root` along rd
- `big_r(S, rope=10)`
- `wrap(root, rd, c, z, rad, a0, turns=1.15, gap=0.115, rope=12, side=1)`: fingers wound round something upright at c (x,y), heights from z down

## pcast

[`films/the-bowl/bowl/pcast.py`](films/the-bowl/bowl/pcast.py) (in 1 films)

The gamer and the kicker. MakeHuman CC0 data, faces that can talk.

- class `Talker()`
- `eyes(h)`
- `finish(s)`
- `gamer()`
- `under_collar(s)`
- `kicker()`
- `face(h, a, fr, vo, who, gain=1.15, fps=24)`

## people

[`films/dry-clean-only/film/people.py`](films/dry-clean-only/film/people.py) (in 72 films)

The cast: the sushi master and the SEALs. Built on character.Human (CC0 MakeHuman data).

- `link(o)`
- `mat(name, col=(0.8, 0.8, 0.8), rough=0.5, metal=0.0, emit=0, **k)`
- `shape(eth, old=0.0, muscle='average', weight='average', ideal=0.5)`
- class `Person(cfg)`, methods garment, layer, skinned, rigid, at: like Human, but wears several garments: outfits=[(name, material function or None, keep(rest positions)->mask or None)]
- `mouth_point(s)`
- `attr(t, name='rest')`
- `cloth(colour, grey='_dye', rough=0.85, camo=None, normal=1.0, sheen=0.2, weave=None)`: garment material: the garment's own folds and seams, in a new colour (or camouflage)
- `fabric(name, col, rough=0.85, scale=500, bump=0.3)`
- `ring(at, R, h, m, tilt=0, n=40, name='ring', sx=1.0, sy=1.0)`: a cloth band: closed loop, radius function R(angle)
- `prim(kind, at, size, m, rot=(0, 0, 0), bevel=0.004, seg=24, name='p')`
- `skull(s)`: measured head: centre, half-width, front, back, top, brow height (rest space)
- `band_radius(sk, z, h, pad)`
- `chef(faces=None)`
- `tan_skin(s, c)`
- `beard(s, sk)`: a short beard: a few thousand real hairs on the chin, jaw and lip, moving with the face
- `apron(s, m)`
- `digit(n, at, size, rot, m)`
- `seal(k=0, detail=True)`
- `helmet(s, sk, shell, dark, glass, web, k=0)`
- `helmet_prop(k=0)`
- `vest(s, tan, web, dark)`

## pizza

[`films/dry-clean-only/film/pizza.py`](films/dry-clean-only/film/pizza.py) (in 14 films)

I SAW THAT: Eye Witness orders a pizza at Tony's, where the kitchen is open and he can see everything. MAKE[letter](d) builds a person: e Eye Witness, c the pizza cook, p Pig Man. pizza() builds the shop; title() the pizza box card. The things that move (the dough, the trash-can lid, the raccoon, spit, mud) are set per shot and played by extras().

- `witness(d)`
- `cook(d)`: Tony's cook: a big man in kitchen whites and a tall paper hat, with a mustache
- `brows(h, m)`: two brows like small mustaches. manic: down in the middle; yell: they jump; shock: up in the middle
- `pig(d)`
- `shrimp_(d)`
- `paper_hat()`: the cook's tall paper hat on its own, sitting on z=0
- `baked(o, r=0.172)`: sauce, cheese and pepperoni on a crust
- `checker(name, a, b, size=0.3)`
- `steel()`
- `dough_mat(kind)`
- `dough(kind='plain')`: a flattened pizza dough, faces up, centred on its middle bottom. kind: plain, mud (and spit on top), trash (mud, spit, a banana peel)
- `can()`: a dented steel trash can with a hinged lid. Returns (body objects, lid)
- `lid_matrix(a)`: the lid, opened by a radians about a hinge at the back of the can
- `tipm(tp, t)`: the can lifted over the counter and tipped out towards the customers: tp=(t0,seconds)
- `raccoon(size=0.62)`
- `pizza_box(open_=0.0, words=True)`: a pizza box; the lid is hinged at the back (+Y) and, closed, covers the base. The words are on top of the lid.
- `menu()`
- `oven()`
- `door()`: the back door, open onto a rainy night: a dark yard, a wet step
- `puddle()`
- `front()`: the front wall with its big window and the night street outside
- `counter()`
- `shop()`: Tony's Pizza at night. Counter across the room, the open kitchen behind it, the window behind the customers
- `book(res, spp)`: the end card: the book standing on Tony's counter, next to Tony's cook
- `title(res, spp)`: the card: a closed pizza box on the steel counter, the lid says I SAW THAT
- `extras(shot, A, fr, T, key, hide, THING)`: dough=[dict(kind, at=point or [[t,point]..], spin=rad/s, tilt, show=(t0,t1), hold=(who,hand,t0,t1,off))], lid=[[t,rad]..] or rad, coon=dict(at, yaw, z=[[t,z]..], rock, nod, show), spit=dict(who,t,to), splash=(t,point), heap=t (a pile of trash out of the can)

## pk

[`films/a-regular-guy/film/pk.py`](films/a-regular-guy/film/pk.py) (in 1 films)

The kitchen the regular guy visits, and the pickles. Metres; floor z=0, the back wall at y=D, open towards the camera (-Y).

- `clear_mix(name, col, k, rough=0.05)`: see-through without noise: mostly transparent, a shine on top. k = how much of the colour stays
- `gherkin(seed=0, L=0.115, R=0.0185, bitten=0.0)`: a whole pickle, warts and all. Middle at the origin, along Z
- `jar(n=9, brine=1.0, lid=True, bill=False, label=True, seed=1, big=1.0)`: a very large jar of pickles. Origin under its bottom; label to -Y. children: lid
- `bend(s, size, z, m, e)`: words wrapped round the jar
- `money()`: one dollar, folded once so that it fits
- `bag()`: a paper bag from the shop with a jar sticking out
- `manhole(at, r=0.4)`
- `cover(r=0.42)`
- `door_panel(e, y, inner=True)`
- `bolts(e, y)`: five bolts on the left edge of the door. each rod is an empty to slide: x +.11 open, 0 shut
- `kitchen()`: returns an object with the moving parts: curtains, lamp, fridge leaf, bolts
- `curtain(s, at, e)`: red check, hangs from its top; turn it to blow it about
- `light(fill=1.0)`

## pk_acts

[`films/a-regular-guy/film/pk_acts.py`](films/a-regular-guy/film/pk_acts.py) (in 1 films)

A REGULAR GUY: the staging, one function per shot. Each builds who and what is in the shot and returns the camera.

- `guy(R, **k)`
- `outside(R, spp=3)`: Nelson's house is the same house in yellow, with a green door
- `carry(R, a, o, off=(0, -0.34, 1.0), rot=Matrix())`
- `up(t, t0=0.1, d=0.32)`
- `S01(R)`
- `S02(R)`
- `S03(R)`
- `inside(R, **k)`
- `sandwich()`
- `setj(R, j, M)`
- `S04(R)`
- `S05(R)`
- `S06(R)`
- `S07(R)`
- `FR(t)`
- `S08(R)`
- `S09(R)`
- `S10(R)`
- `S11(R)`
- `S12(R)`
- `LH(t)`: his left hand: on the lid, then away with it
- `S13(R)`
- `plug()`
- `armonly(R, hp)`: his arm on its own, up out of the drain

## place

[`films/living-records/film/place.py`](films/living-records/film/place.py) (in 10 films)

place.py : LIVING RECORDS, inside and from the street. x runs along the counter (y=0), Vice Principal Void stands behind it (+y), the back wall is at y=BK, the shop window and the door are at y=FR. build(view): B towards the back wall, F towards the street, A both, E from the street, N nowhere (a back room with one lamp).

- `sign(at, lines, w, h, bg, ink, rot=0, emit=0.0, parent=None)`: lines: (text, height above the middle, size)
- `floor()`
- `counter()`
- `jars(x0, x1, zs, y=BK - 0.16, seed=1, step=0.165, gap=None)`
- `sleeves(x0, x1, zs, y=BK - 0.05, seed=2, s=1.0, step=0.46, skip=None)`
- `crate(at, turn=0, n=14, seed=3, label=None, pop=True)`: a bin of records to go through. Customers stand at -y of it
- `back(neon=True, gap=None, plain=False, skip=None)`
- `sides()`
- `front(out=False, banner=True, door=0.0)`: the wall to the street: a window from x=-2.9 to .7, and the door
- `street()`: what is across the road
- `lights(view)`
- `gramo(R, rec=None, arm=0.0, **k)`
- `build(R, view='B', gram=True, arm=0.0, neon=True, bins=True, gap=None, plain=False, banner=True, door=0.0, counter_=True, skip=None, **k)`
- `outside()`
- `nowhere(R)`: the back of the shop, after closing, as far as the one lamp reaches

## place_k

[`films/time-out/film/place_k.py`](films/time-out/film/place_k.py) (in 1 films)

place.py : Doreen's Diner on karaoke day, and everybody in it. The stage stands where the window booths were, the audience sits on the counter stools with their backs to the counter. x runs along the counter (y=0), the kitchen is at -y, the stage at y=3..4.45, .22 up. Screen: what the karaoke machine shows; it thinks the singing could be better.

- `doreen()`
- `fit(d, s, w, big=400, wt='ExtraBold')`
- `picture(k)`: k: kind|words|more. T title, L a line of the song with so many words lit, W a remark, S the score
- `glow(name, p, k=1.3)`
- `pane(w, h, m, name='pane')`
- `screen(R, states)`: states: [(second, key)]; each holds until the next
- `curtain(R, sway=0.0)`: gold foil strips, the cheapest glamour there is
- `mic(x, y=3.12, h=1.42, tilt=0.0)`
- `stage(R, states, sway=0.0, mics=True)`
- `front(M)`: the window side without the booths that stood where the stage is
- `sign(kind='wall')`: KARAOKE TODAY. ONE SONG = ONE SOUP.
- `table(x, y, salad=True)`
- `bowl(R, at=None)`: the prize. at: a place or a function of the time
- `lights(R, view, show)`
- `build(R, view='W', states=((0, 'T|KARAOKE|one song = one soup'),), show=0.0, sway=0.0, card=None, mics=True, tab=True, salad=True, soup=True, stools=True)`: view: W towards the stage (no kitchen), K towards the kitchen, A both

## place_n

[`films/say-it-out-loud/film/place_n.py`](films/say-it-out-loud/film/place_n.py) (in 1 films)

place_n.py : small things that happen in Say It Out Loud: the order pad with a slice on it, pastrami in Mr. Noon's face, pastrami coming down.

- `pad(R, w, slice_=None)`: an order pad in the left hand and a pencil in the right; slice_: the second at which the slice on it is eaten (the right hand takes it instead of the pencil)
- `facefull(R, w, L, src)`: L: (second, place on the clock face (x, out, z), turn, size): slices that fly in from src and stick to Mr. Noon's face, and slide a little
- `rain(R, n, t0, t1, at, seed=1)`: slices coming down on a party
- `tear(R, w, t0, t1)`: one tear, from a man who does not

## places

[`films/one-bomb/film/places.py`](films/one-bomb/film/places.py) (in 10 films)

Where they get caught: the border post, a shopping street, the mall. border(), street(kind), mall(kind)

- `far_city(at, n, seed, w, rng=(18, 70), d=30, axis='x')`
- `winmat(n, c)`
- `sky(sun, rot=0, strength=0.9)`
- `cone(x, y)`
- `border()`: the road runs along Y. The frogs come from -Y; the city is at +Y
- `curvepole(x, y, m)`
- `awning(x0, x1, y, z, c1, c2, d=1.1)`
- `street(kind='banana')`: facades at y=3 looking at -Y, pavement 0..3, road below 0
- `mall(kind='gnome')`: a corridor along X, 6.6 wide, shops both sides

## precinct

[`films/i-dont-know/film/precinct.py`](films/i-dont-know/film/precinct.py) (in 1 films)

place.py : the two ends of the telephone line. SHOP: Madame Hem's, which has less in it every time we look. STATION: the Cranberry Hills police, one long desk, five telephones, one cell. Shop: she stands behind the counter at x=4.76, looking at -x; the runway is at x=0, the street door at -y. Station: the desk is at y=0, the officers face -y, the cell is on the right.

- `pc(g, *a, **k)`
- `first()`
- `third()`
- `big()`
- `beanie()`
- `burglar()`: striped shirt, mask, beanie (as in Market Price)
- `sack(words=('NOT', 'MINE'), fat=1.0)`
- `goods()`: what the Snail wants from the counter side of the shop, each one a maker
- `dress_form()`
- `shop(R, gone=(), phone=True, sign=True)`: gone: any of r0 r1 r2 r3 (the rails) chairs shirts till form curtain signs counter, or 'all'
- `snail(R, at, yaw=0, go=None, v=0.0, load=(), look=None, face=None, z=0.0, s=1.35, s_front=False)`: the Snail. go(t): metres so far. load: what he has on his back, from: rail, till, form, chairs, umb, sign, curtain, dummyrail
- `cord_between(R, a, b, n=46, sag=0.16)`: a curly cord that stretches as far as it has to. a, b: places or functions of the time
- `ear_matrix(R, w, side)`: the handset, held at a person's ear on that side: +1 left, -1 right
- `phone(R, at, turn=0, holder=None, side=1, mic=False, ring=None, lift=None, rest=None, cord=True, via=None, tomic=None)`: at: where it stands. holder: a letter; the handset is at that person's ear, or (mic) in the hand like a microphone. lift: from that second only. ring: hops on these seconds. rest: (place, turn) of a handset off the hook
- `picture(name, W_, H_, dr)`
- `pane(w, h, m, at)`
- `font(s, w='Black')`
- `wanted(im, d)`
- `days(im, d)`
- `station(R, ring=(), call=0, door=0.0, lampk=1.0, phones=True)`: ring: seconds when all the telephones hop. call: which phone the call is on. door: how far the cell is open, degrees, or a function of the time
- `build(R, where='shop', **k)`

## props

[`films/dry-clean-only/film/props.py`](films/dry-clean-only/film/props.py) (in 67 films)

Things: sushi, the knife, the carbine, and the poof.

- `join(objs, name)`
- `rice_mat()`
- `fish_mat(kind)`
- `grains(n, sampler, seed, L=0.0052, R=0.0014)`: n rice grains in one mesh
- `nigiri(kind='salmon')`
- `maki(kind='salmon')`
- `sushi(k)`
- `salmon_block()`
- `slab()`
- `knife()`
- `carbine()`
- `smoke_mat(i, tint)`
- class `Poof(at, t0, frames, fps=24, size=1.0, seed=0, slow=1.0, petals=46, smoke=True)`: a burst of magic smoke, cherry petals and gold sparks at a place and time

## props_

[`films/cant-stop-the-magic/film/props_.py`](films/cant-stop-the-magic/film/props_.py) (in 1 films)

props_.py : what they hold, and the rats of Can't Stop the Magic.

- `boards(R)`: each has a board standing on its tail beside the right hand
- `hold_book(R, w)`
- `prone_book(R)`: he has not stopped reading
- `pts(a, bone, rest, t)`
- `sprinkle(R, w, n=50, seed=3)`: cheese and lettuce on somebody's helmet and shoulders
- `snow(R, at, n=120, box=1.2)`
- `lunch(R)`: a leaf on his head and one on the page
- `eyes(R)`
- `pour(R, n=34)`: one comes out and has a look. Then the others
- `surf(x, y, ahead=1, pose='run', hop=0.0, dy=0.0)`: a rat on the curve at arc length x, running towards ahead (+1: +X)
- `wave(R, n, S)`: a wave of rats behind him: S(t) is where he is on the curve, and they are where he was a moment ago
- `comet(R, n=40)`: they fly after him in one long tail
- `eaten(R, tl=0.7, tr=1.55)`: they catch up; the left taco goes at tl, the right one at tr
- `barefoot(R)`
- `bib(R)`
- `plate(R)`
- `shade(R, at, r)`: his shadow, getting bigger: a card the camera cannot see
- `dustmat(i, c)`: dust: thick in the middle of every puff and nothing at its edge
- `cloud(R, at, k=1.0, t0=0.0, n=170, fade=0.75)`: a cloud of dust and salad that bursts at second t0, hangs and thins out
- `audience(R)`: rats along the left edge, chewing
- `chew(R, i, r)`
- `sign(R, at, t0, t1)`: the rules, which shake when he lands on them

## rat

[`films/cant-stop-the-magic/film/rat.py`](films/cant-stop-the-magic/film/rat.py) (in 2 films)

Fat Rat: a man with a rat's face, more or less. Built like the pig man (folk.py): a soft muzzle pushed out of the human face, round ears, whiskers, two long teeth, a bare tail. A huge belly on thin legs, a head that is too big and one eye that is bigger than the other. He wears a velvet smoking jacket. rat() -> person

- `sculpt(s)`
- `skin(h)`: thin grey-brown hide; pink where the hair stops: muzzle, ears, hands, tail
- `ear(sx, m, sk)`: round, thin and far too large, like a satellite dish
- `bright(o, k=0.55)`: small eyes under a heavy brow go black in shade: they glow a little, so they always read
- `rat(light=False)`

## rats

[`films/cant-stop-the-magic/film/rats.py`](films/cant-stop-the-magic/film/rats.py) (in 1 films)

rats.py : ordinary rats, a lot of them. mesh(pose) one rat, nose to -Y, paws on z=0, 30 cm without the tail. Swarm(R, n, where) puts them somewhere at every moment.

- `sdf(P, balls, caps, k=0.02)`
- `mats()`
- `mesh(pose='stand')`
- `put(at, yaw=0, pose='stand', s=1.35, pitch=0, roll=0)`
- class `Swarm(R, n, where, size=1.35, seed=1)`, methods tick: where(i, t) -> None, or (matrix without scale, pose name) for rat i at second t
- `gait(u)`

## reach

[`films/arms-length/film/reach.py`](films/arms-length/film/reach.py) (in 1 films)

Things that are only in ARM'S LENGTH: the grabber, its tag, the receipt, the counter that floats, the yellow line, the scanner and the stamp.

- `root(n)`
- `par(e, L)`
- `since(n0)`
- `aim(p, q, roll=0)`: held at p, cups at q: local +Y runs along the tube, +Z is up
- `tag(e, at=(0, 0.3, -0.03), k=1.0)`
- `grabber(op=0.0, tagged=True)`: returns the root; its two jaws are called runner_jaw and turn in local Z: 0 is shut, 1 wide open
- `jaws(e, k)`
- `receipt(l=0.17, w=0.058)`: hangs from the origin, printed side towards -Y
- `sign(e=None)`: the wet floor sign, with words that can be read
- `line(y=-1.83, x=1.1, words=True, flip=False)`
- `counter()`
- `scanner()`
- `form()`: returns form on the counter, for the stamp
- `inked()`
- `stamp()`
- `pocket(h, full=True)`: the breast pocket of his suit, on his left, and what sticks out of it

## record

[`films/how-do-i-look/film/record.py`](films/how-do-i-look/film/record.py) (in 4 films)

Records Madame Hem (Kokoro, new voice) and, until the ElevenLabs file is here, a stand-in for Eye Witness. Writes vo/*.mp3 and words.json


## records

[`films/living-records/film/records.py`](films/living-records/film/records.py) (in 1 films)

records.py : the living records. A record with a face on its label, white gloves and shoes, songs that can be seen (notes), and the jars they end up in. r=Rec(R,'s',at=(x,y,z),...) : every argument a number, a list of [second, value] or a function of the time, like void.Void. The whole thing is computed for each picture (R.TICK).

- `once(name, *a, **k)`
- `up(t)`
- class `Rec(R, letter='s', at=(0, 0, 0), yaw=0.0, size=1.0, lay=0.0, spin=0.0, bob=0.0, lid=0.3, brow=0.0, gaze=(0, 0), arms=REST, legs=0.13, limbs=1, spent=0.0, smile=0.3, show=1.0, tilt=0.0, wide=0.0, name=None, beat0=0.0, bite=None, open_=0.0)`, methods g, centre, upd: letter: whose voice moves the mouth. arms(t): both gloves, out/forward/up from the edge of the record. spent 0..1: it has been heard. lay: degrees it is tipped back, 90 is flat. spin: turns of the face. limbs=0: no arms and legs. bite: seconds from which a piece is missing
- `note_mesh(k=0, m=None)`: a song, or a bit of one
- `note(R, at, show=lambda t: 1.0, k=0, size=1.0, m=None, turn=0.0)`: at: function of the time; show: its size 0..1
- `stream(R, p0, drift=(0, 0, 0.5), t0=0.0, t1=9.0, every=0.35, life=1.2, size=0.9, spread=0.12, seed=0)`: notes that come out of somebody (p0: place or function of the time)
- `jar(at, k=0, lid=True, song=True, label='HEARD', parent=None, s=1.0, turn=0)`: where a song goes when it has been heard
- `sleeve(at, col, title=None, rot=(0, 0, 0), parent=None, s=1.0, art=0, ink=(0.95, 0.92, 0.82))`: a cardboard sleeve, 36 cm, facing -y
- `gramophone(at, turn=0, R=None, spin=None, rec=None, arm=0.0, s=1.0)`: a turntable with a horn. arm: 0 the needle is on the record, 1 it is up and away

## reg

[`films/a-regular-guy/film/reg.py`](films/a-regular-guy/film/reg.py) (in 1 films)

The regular guy. He lives in the sewer and he eats pickles. He has no name and there is nothing unusual about him.

- `split(h, part, zb)`: one outfit, three colours: shirt above the belt, trousers below it
- `man()`
- `combover(h)`: what hair there is, arranged. Plus the ring round the back.

## rest

[`films/business-meh/film/rest.py`](films/business-meh/film/rest.py) (in 2 films)

HAPPY CLUCK. Counter along X, its top at Z0, front edge at y=0, staff at y>.9, kitchen wall at y=3.2; lobby y<0, glass front at y=YF with the door; car park beyond. Customers' side is -Y.

- `tiles(name, a, b, g, sz, rough=0.22, rot=(0, 0, 0), w=None, off=0.0, mort=0.02)`
- `pal()`
- `logo(at, size, rot, M, lit=0, two=True)`
- `carton(M, at=(0, 0, 0), turn=0)`: an open six-piece box: x wide, y deep, lid up at the back
- `tub(at, col=(0.8, 0.47, 0.025), name='HONEY MUSTARD')`
- `cups(at, n, M, c='yel')`
- `counter(M, box_=True, clear=False, lamps=(-0.5, 0, 0.5))`: the steel pass with lamps over it
- `kitchen(M)`
- `menus(M)`: lit boards over the counter
- `floor()`
- `lobby(M, ceil=True)`
- `door(M, fr, g)`: hinged at DX0 (camera right when you look at the street), opens outwards. Rotate .rotation_euler.z
- `tables(M, only=None)`
- `sky(strength=0.9, rot=0, sun=None, grade=((2.1, 0.92, 0.38), (0.95, 0.74, 0.8)))`
- `lot(M, facade=True, cars=True, lines=True)`
- `lights(k=1.0)`

## resto

[`films/now-with-ham/film/resto.py`](films/now-with-ham/film/resto.py) (in 5 films)

Chez Bernard: a small candle-lit restaurant at night. Also the waiter, the bag of chips and the chalkboard.

- `noisy(name, a, b, scale, rough=0.7, stretch=(1, 1, 1), bump=0.2)`
- `lathe(pr, m, at, n=32, name='lathe')`
- `table(at, R=0.4, h=0.76, near=False)`: round table with a white cloth, a candle, and glasses
- `candle(at)`
- `pendant(x, y, z=2.15, w=26)`
- `frame(x, z, w, h, col)`
- `board(end=False)`: the specials
- `build(end=False, near=True)`
- `light()`
- `chips()`: a pillow bag, 20 cm wide, standing, front to -Y
- `waiter()`

## rider

[`films/dry-clean-only/film/rider.py`](films/dry-clean-only/film/rider.py) (in 34 films)

Seats, stands and pedals a person. pose(t) returns, in the space of a moving frame M (front = -Y, floor = z 0): M, hips, pelvis=(forward, yaw, roll) degrees, spine (total bend), feet {side: (ball of foot, heel-up degrees, toe-out)}, knee (outward spread), head (yaw, nod, roll), hands (world targets as in actor.py), look (world point, weight), grow

- class `Rider(person, pose, fps=24)`, methods world, ankle, solve, bake
- `grip_bar(M, i, side, **k)`: hand on the tandem's handlebar i (0 front, 1 rear); M = bike matrix
- `seat_pose(M, i, ang, person, lean=14, hands=(1, 1), bounce=0.0, feet=True, **k)`: riding position on saddle i

## room

[`films/dry-clean-only/film/room.py`](films/dry-clean-only/film/room.py) (in 11 films)

The diner for LUNCH ENDS AT TWO: both sides of the room at once, a door that opens, a fan, the hot street outside.

- `cake(n, at, turn=0, scale=1, **k)`
- `front(M, door=None)`: booths, windows, a door that opens. door(t) 0 shut .. 1 open
- `fan(M, at=(0, 1.6, 2.62))`: a slow ceiling fan; returns what turns
- `street()`: two in the afternoon, too bright to look at
- `light(view)`
- class `Room()`
- `bell(at)`
- `build(view)`: view: 'W' towards the windows (no kitchen, so the camera may stand where it was), 'K' towards the kitchen, 'A' both

## rooms

[`films/not-beans/film/rooms.py`](films/not-beans/film/rooms.py) (in 4 films)

museum(mode) and nanas(): the two new places. Museum modes: night (alarm), late, plinth, dark, morning.

- `painting(i, at, w, rot=0)`
- `spot(at, to, w, col=(1, 0.86, 0.68), deg=34)`
- `rope(pts)`
- `pedestal(x, y, label=None, h=1.0, w=0.46)`
- `museum(mode='night', empty_ped=True)`
- class `Alarm(t1)`, methods key: two red beacons that sweep round, on until t1
- `glb(n, at, turn=0, scale=1)`
- `nanas(lit=0)`: x along the room; the hall door is at -X, Nana comes from there; the lamp's table is at +X

## roots

[`films/farty-boys-promo/film/roots.py`](films/farty-boys-promo/film/roots.py) (in 4 films)

ROOT CAUSE: the woods, the bullet tree, the hole, the roots and the pot they grow out of. PLACES[name](shot, W, fr, T, TICK, key, hide) builds a set and returns the things in it that can be shot. props(...) adds what depends on the actor: shovel, lantern, watering can, bullets in the hand.

- `M_(n, *a, **k)`
- `earthy(name, c0, c1, scale=3.0, bump=0.7, dist=0.03, rough=0.95, stretch=(1, 1, 1), spec=0.2, attr=None, c2=None)`: two browns and a bump, in metres; attr mixes in a third colour where the attribute is 1
- `bark()`
- `dirt()`
- `turf()`
- `dry()`: uncooked spaghetti
- `emitter(name, col, k)`
- `fog(names, col, near, far, most=0.93)`: distance turns into mist. Cheap: no volumes
- `sky(lo, hi, k=1.0, top=0.45)`
- `sun(d, e, col, soft=0.02)`
- `disc(at, r, m, to=(0, -1, 0), n=64)`
- `moon(at, r)`
- `stars(n=170, y=70, seed=2)`
- `bullet(ripe=True)`: hangs from its stem at the origin, nose down, one unit long
- `fruit(at, L, ripe, rng, parent=None)`
- `resample(P, k)`
- `grow(p, d, L, r, depth, rg, out, tips, wob=0.2)`: one branch and everything that grows on it
- `limbs(out, name, m, parent=None)`
- `tree(fr=None, T=None, key=None, arms=None, ripe=False, at=TB, size=0.235, leaves=False, ripen=None, fat=1.35)`: arms=(fl,fr): degrees each big limb is raised, functions of time. Returns every part
- `twig(fr, T, key, hide, at, ripen=None, drop=None, only=None)`: a close branch with nine bullets on it. ripen=second they fill out, one after another; drop=second one lets go
- `gz(x, y, pit=False)`
- `ground(pit=False, c=(0, -1), big=46, n=150, grass=9000, tall=0.2, flat=False, area=8.0)`
- `nightlight()`
- `hill(shot, W, fr, T, TICK, key, hide)`
- `woods(shot, W, fr, T, TICK, key, hide)`
- `stick(a, b, n, rg, bend=0.05)`: a root made of dry spaghetti: straight, then a corner, then straight
- `cutaway(shot, W, fr, T, TICK, key, hide)`
- `tunnel(shot, W, fr, T, TICK, key, hide)`: the end of the hole: raw earth and a great deal of dry spaghetti
- `snapper(A, t0, x, fr, T, TICK)`: one root in front of him; his fist closes on it and at t0 it breaks
- `pot()`: a flower pot. A large one
- `rota(at, turn)`
- `steam(fr, T, S, n=6)`: soft steam: each entry (start, x, y, z, size) sends up n see-through wisps, one after another
- `cave(shot, W, fr, T, TICK, key, hide)`
- `desk(shot, W, fr, T, TICK, key, hide)`
- `shovel()`
- `digpose(at, z, yaw, rate=1.05)`: matrix of the shovel in time: stab, lift, throw over the shoulder
- `digging(at, z, yaw, rate=1.05)`
- class `Clods(src, rate, dirn, n=90, floor=0.0, spread=1.0, off=0.62, k=1.0)`, methods tick: earth leaving a hole
- `lantern()`
- `can()`
- `props(shot, A, fr, T, TICK, key, hide)`

## rugs

[`films/dry-clean-only/film/rugs.py`](films/dry-clean-only/film/rugs.py) (in 12 films)

RUG EXCHANGE, the commercial. The shop front from Rug Pull in daylight, its salesman (a loud suit and a loose toupee), and rugs that get pulled out from under people. MAKE[letter](d) builds a person: r the salesman, p Pig Man, g Granny, b the gym guy, s Shrimp Detective. book() is the end card, extras() plays the rugs.

- `toupee(seed=2, n=5200, a=0.078, b=0.098, h=0.046)`: a rug for the head: sits on z=0, front is -Y. A flat little island of ginger hair with a big swoop at the front
- `ownhair(sk, seed=4, n=2600)`: what he really has: short grey hair round the back and the sides
- `plaid(col, line=(0.8, 0.6, 0.26), line2=(0.5, 0.08, 0.03), V0=None)`: a loud suit: windowpane checks over the garment's own cloth; V0=(z of the button, z of the collar, half width): shirt and tie inside the lapels
- `tan(h, k=(1.0, 0.8, 0.66))`: a man who has been on holiday, or under a lamp
- `seller(d)`
- `pig(d)`
- `shrimp_(d)`
- `gym(d)`
- class `Carpet(at=(0, 0), W=1.9, D=1.25, yaw=0.0, kind='persian', pull=None, lift=None, z=0.0, rep=1, wave=1.0)`, methods pts, mesh, fringe, edge: a rug lying at `at`, its long side W along `yaw` (degrees). pull(t) metres it has been dragged forwards, lift(t) how high its front edge is held
- `held(k, b)`: the point on the front edge of a rug (its shot data), for a hand to hold
- `lid()`
- `shop(fps, fr, t0, tk='ad')`
- `extras(shot, A, fr, T, key, hide, THING)`
- `book(fps, fr)`: the end card: the book standing on a Persian rug outside the shop, next to what is left of the salesman

## say_ads

[`films/first-national-bank/film/say_ads.py`](films/first-national-bank/film/say_ads.py) (in 3 films)

say_ads.py ASSETS : records the lines of this commercial (LINES.json beside it) with Kokoro, pushed like a TV ad by shout.push


## scam

[`films/one-bomb/film/scam.py`](films/one-bomb/film/scam.py) (in 9 films)

The card trick, running behind everything: the dealer shows a deck, the big one cuts it with a sword, the tongue takes the wallet. tau: 0 deck up, 2.5 on the table, 5.0 the cut, 7.2-7.7 the tongue, 8.2 on: the victim looks for the wallet.

- `sword_at(k, at, yaw, t)`
- class `Scam(c, X)`, methods props
- `blend(A, B, k)`

## scenes

[`films/in-flight-meal/film/scenes.py`](films/in-flight-meal/film/scenes.py) (in 1 films)

IN-FLIGHT MEAL: what is where in each shot. X is film.Ctx: X.person, X.world, X.clouds, X.cam, X.sushi, X.poof. In the falling shots everybody hangs near the origin and the town and the clouds come up.

- `T_(x, y=0, z=0)`
- `sm(a, b, t)`
- `shadowed()`
- `seat_for(X, path, on=None)`: an airline seat that stays with somebody who is still buckled in
- `frozen(o)`: a still copy of a posed person, light enough to have dozens
- `crowd(X, n, seed, where, spin=0.5, fall=0.0)`: passengers further off: plain figures in their own clothes, arms and legs out
- `luggage(X, n, seed, where, spin=1.2)`
- `cap_for(o, kind='captain')`: what a passenger keeps after the poof, on a duck
- class `Duck_(kind='white', keep=None, size=1.5, i=0)`, methods go
- `gull(X, path, on=lambda t: True, rate=2.6, wing=lambda t: True, ph0=0.0)`
- `balcony(z=0.0)`: forty floors up: rail, flower boxes, a door, and the rest of the tower
- `can()`
- `granny(X, look, **k)`
- `rig3(X, hen=None, ost=None, pen=None, on=lambda t: True, run=1.0, flapk=None, look={}, talk=True, lids=(0.0, 0.0))`: the three that cannot fly. each: path(t)
- `fall(H, v, off=(0, 0))`
- `wind(X, n=16, seed=1, v=34.0, box=(3.2, -1.4, 5.0, 3.2))`: thin streaks that go up: how fast they are falling
- `S01(X)`
- `S01A(X)`: he flies through the air: beside him, clouds going past, the town and the sea far below
- `S02(X)`
- `cabin_folk(X, b=None, t_=None)`
- `S03(X)`
- `ways(t)`
- `S04(X)`
- `S05(X)`
- `S06(X)`
- `S07(X)`
- `S08(X)`
- `S09(X)`
- `S10(X)`
- `fan(X, a, S, n=4, on=lambda t: True)`: pieces of salmon held between the fingers
- `S11(X)`
- `S12(X)`
- `into(a, t0, t1, frm)`: a straight flight into somebody's mouth
- `S13(X)`
- `S14(X)`
- `flock(X, base, lead=True, n=9, rate=3.4, wing=lambda t: True, scale=1.9, quack=None, places=None)`
- `S15(X)`
- `trio_at(t, k=0)`
- `S16(X)`
- `S17(X)`
- `S18(X)`
- `S19(X)`
- `S20(X)`
- `S21(X)`
- `hold(X, t0, drop, pos=lambda t: V((0, 0, 0)), yaw=10, **k)`: all three in his arms: the ostrich under the right one, the penguin under the left, the hen in front
- `S22(X)`
- `S22B(X)`: close: his face between an ostrich and a penguin, with a hen on his head
- `S23(X)`
- `bigroll()`
- `cling(X, pos=lambda t: V((0, 0, 0)), on=lambda t: True, look={}, **k)`: they hold on to him, whatever he is doing
- `S24(X)`
- `S25(X)`: he does not hand it out. He eats it himself, all of it, in one go
- `whale(X, path, jaw=None, lid=lambda t: 0.0, up=lambda t: 0.28 * sin(2 * pi * 0.55 * t), side=lambda t: 0.0, on=lambda t: True, sc=1.0, fin=None)`
- `smwhale(X, path, jaw=None, **k)`: Sushi Man, a whale
- `back(w, x, y)`
- `riders(X, WM, w, look={}, flapk=None, run=0.12, size=1.0, shift=0.0, on=lambda t: True, hop=lambda t, i: 0.0, **k)`: the three on his back, holding on
- `S26(X)`
- `pole(X, frm, tip, L, sc=1.0, kind='salmon', size=20.0, on=lambda t: True)`: one long chopstick, a string and the bait. frm(t), tip(t): its ends; L(t): length of string; returns where the salmon hangs
- `rider(X, WM, w, look, aim, tipL=4.6, soot=0.55, **k)`: he stands on its nose, holding the chopstick with both hands. WM(t): the whale's matrix; aim(t): where the tip points, in the whale's space
- `S27(X)`: table service: he stands on its nose and turns to the big eye beside him
- `S27B(X)`
- `towers(X, items)`: tall neighbours, close to the camera, with proper windows
- `S27(X)`: from behind: he passes the camera and flies away over the town, towards the hills, with the three on his back and the flock after him

## score

[`films/a-regular-guy/film/score.py`](films/a-regular-guy/film/score.py) (in 1 films)

- `clang(t, g=0.6, p=0.0, f=310, d=1.1)`
- `bolt(t, g=0.5, p=0.3, k=0)`
- `crunch(t, g=0.6, p=0.0, n=9)`: a pickle between the teeth: one big snap, then crackle and wet
- `chew(t, g=0.28, p=0.0)`
- `bubble(t, g=0.14, p=0.0, lo=220, hi=620)`
- `gurgle(t, d, g=0.16, p=-0.1)`
- `splash(t, g=0.5, p=-0.1, d=0.9)`
- `sniff(t, d, g=0.5, grow=1.0)`: breathing in: air through two nostrils, getting narrower and louder
- `squeak(t, d=0.1, f=900, to=1500, g=0.14, p=0.0)`
- `rattle(t, g=0.2, p=0.0)`
- `jingle(a, b, g=1.0, mel=True, bar0=0)`
- `endsting(t)`

## score_dco

[`films/dry-clean-only/film/score_dco.py`](films/dry-clean-only/film/score_dco.py) (in 1 films)

- `muzak(a, b, g=1.0, k0=0, full=False)`: the tune from the shop's commercial. Played politely, or not
- `pulse(a, b, g=1.0, m=28, bt=0.5, tick=True)`
- `crunch(t, g=0.3, p=0.0, n=7)`
- `rustle(b, t, d=0.3, g=0.08, p=0.0, lo=2500)`
- `hiss(t, d=0.7, g=0.3, p=-0.5)`
- `squeak(t, g=0.14, p=0.0, f=1150)`
- `bell(t, g=0.16, p=0.2)`
- `plink(t, g=0.25, p=0.1)`
- `scan(t, d, g=0.05)`

## score_din

[`films/doreens-diner/film/score_din.py`](films/doreens-diner/film/score_din.py) (in 1 films)

- `buzz(t, d, g=0.02, p=0.0)`
- `lounge(a, b, first=0)`

## score_gum

[`films/gummy-bear-emporium/film/score_gum.py`](films/gummy-bear-emporium/film/score_gum.py) (in 1 films)

- `clink(t, g=0.16, p=0.3)`
- `snatch(t, p=0.35, g=1.0)`
- `flap_(t, g=0.3, p=0.3)`
- `munch(t, g=0.14, p=0.4)`
- `rustle(t, g=0.16, p=0.0)`

## score_lib

[`films/housewarming/film/score_lib.py`](films/housewarming/film/score_lib.py) (in 2 films)

- `spec(a, f)`
- `voice(a)`
- `swp(f, d)`
- `loopn(d, lo, hi, seed=0, rate=0, dep=0)`
- `street(d)`
- `crackle(d, dens=16, seed=0, lo=1200, hi=6500)`
- `roar(d, seed=0, lo=90, hi=1500)`
- `F(a, s, t, g=1.0, pan=0.0)`
- `whomp(s, t, g=0.8)`
- `click(s, t, g=0.4, f=2600, pan=0.0)`
- `step(s, t, g=0.3, pan=0.0, soft=False)`
- `squish(s, t, g=0.12, pan=0.0)`
- `cloth(s, t, d=0.25, g=0.12, pan=0.0)`
- `shim(s, t, g=0.05, n=9, up=True)`
- `croak(s, t, g=0.25)`
- `ding(s, t, g=0.2, m=93)`
- `jingle_(s, t, g=0.12, n=7, pan=0.0)`
- `page(s, t, g=0.35)`
- `whoop(s, t, g=0.1)`
- `lounge(a, b, g=1.0, drums=1.0, lead=1.0, up=0, start=0, st=0.0, fin=0.02, fo=0.06)`: the two of them at home: an electric piano, a round bass, a brush on a cymbal
- `hit(t, ns, g=0.07, d=1.2)`
- `sting(s, t, ns=(57, 60, 64), g=0.3, gap=0.14)`
- `pad(s, t, d, ns, g=0.05, a=0.4)`
- `muzak(a, b, g=1.0, start=0)`

## score_mel

[`films/melikoi-also-a-detective/film/score_mel.py`](films/melikoi-also-a-detective/film/score_mel.py) (in 1 films)

- `jingle(a, b, riffs, horn=True)`

## score_sho

[`films/sole-mates-shoes/film/score_sho.py`](films/sole-mates-shoes/film/score_sho.py) (in 1 films)

- `sniff(t, g=0.1, p=0.0)`
- `waltz(a, b, first=0)`

## score_tail

[`films/housewarming/film/score_tail.py`](films/housewarming/film/score_tail.py) (in 2 films)

- `room(x, d=0.4, w=0.12)`
- `limit(x, c)`
- `lufs(p)`

## score_trap

[`films/bear-trap/film/score_trap.py`](films/bear-trap/film/score_trap.py) (in 1 films)

- `clink(t, g=0.16, p=0.3)`
- `flap_(t, g=0.3, p=0.3)`
- `munch(t, g=0.14, p=0.0)`
- `rustle(t, g=0.16, p=0.0, d=0.16)`
- `sniff(t, g=0.25, p=0.0)`
- `gulp(t, g=0.4, p=0.0)`
- `slither(t, d, g=0.3, p0=0.0, p1=0.0, f0=900, f1=900)`: dry scales along something, faster in the middle
- `squeak(t, d, g=0.1, p=0.0, f=620)`
- `clang(t, g=1.0, p=-0.3)`
- `click_(t, g=0.4, p=0.0)`
- `tiptoe(a, b, lead=True, g=1.0, half=False)`
- `dream(t, ms, d, g=1.0, lo=41)`

## score_trk

[`films/tracksuit-suits/film/score_trk.py`](films/tracksuit-suits/film/score_trk.py) (in 1 films)

- `vac(b, t, d, g=0.3, p=0.3, end=False)`: a vacuum cleaner, with gummy bears rattling through the hose
- `lead(t, d, m, g=0.035)`

## script

[`films/bear-trap/film/script.py`](films/bear-trap/film/script.py) (in 2 films)

writes ../SCRIPT.md from the shot list: script.py OUT.md


## sea

[`films/a-regular-day/film/sea.py`](films/a-regular-day/film/sea.py) (in 1 films)

Koi and octopus, both modelled and moved from scratch.

- `rotm(axis, a, p=(0, 0, 0))`
- `koi_mesh()`
- `koi_mats(kind, seed)`
- class `Koi(kind='kohaku', seed=0)`, methods swim
- `octo_mesh()`: rest: arms straight out, slightly below the head
- `octo_weights(V)`: bone 0 body, 1 mantle, then 12 to an arm
- class `Octopus(col=(0.52, 0.1, 0.05))`, methods pose

## sell

[`films/rug-exchange/film/sell.py`](films/rug-exchange/film/sell.py) (in 1 films)

sell.py KOKORO_DIR : every voice in the Rug Exchange ad, all Kokoro (free, on this computer). The salesman is pushed with shout.py's method: a bright, nasal, much too loud man. r1-r6 the salesman, s1 Shrimp Detective (his Kokoro stand-in, record_line.py's tone), p1, p2 Pig Man's screams, g2 Granny's, b2 the gym guy's.

- `warp(v, F0, hold=[], shift=1.0, eq=None, vib=0.012, rate=6.5)`
- `press(y, d=0.95)`
- `push(v, lift, wide, hold)`
- `cut(y, th=0.03)`
- `say(txt, st, sp)`
- `save(n, y)`
- `scream(n, st, d, pts, shift, rough=0.0, txt='Aaah!')`

## setpieces

[`films/dry-clean-only/film/setpieces.py`](films/dry-clean-only/film/setpieces.py) (in 72 films)

The grocery store, parking lot, carts, corral, cars and $100 bill.

- `link(o)`
- `mat(name, col=(0.8, 0.8, 0.8), rough=0.5, metal=0.0, emit=0, **k)`
- `texmat(name, folder, size, tint=(1, 1, 1), rough=1.0, bump=1.0)`
- `box(lo, hi, m, name='box', bevel=0)`
- `boxes(items, name)`: many boxes in one mesh; items = (lo,hi,material index)
- `text(s, at, size, m, rot=(90, 0, 0), depth=0.0, font='ExtraBold', align='CENTER')`
- `curves(paths, r, m, name, res=2)`: paths: list of (points, closed). Round-cornered tubes turned into one mesh.
- `rnd(pts, r=0.04, n=5, closed=False)`: rounds the corners of a polyline
- class `CartKit()`, methods make: A wire shopping cart, facing +Y with its handle at the origin. Meshes are shared by every cart.
- `imported(path, at, turn=0, scale=1, keep=None)`
- `copy_of(new, at, turn=0, scale=1, swap=None)`: linked copy of an imported group
- `lot(cars=True)`
- `facade()`
- `dressing()`
- `cars()`
- `corral(kit, skip_last=False)`: open end towards -Y; four carts already nested inside
- `bill_image()`
- `bill(w=0.235, h=0.1)`: origin at one short edge, extends along +X
- `daylight()`

## setroom

[`films/living-records/film/setroom.py`](films/living-records/film/setroom.py) (in 23 films)

The sushi bar at night: hinoki counter, cedar walls, paper windows, lanterns. Metres. The door is at +Y, the counter at -Y.

- `tex(name, folder, size, tint=(1, 1, 1), rough=(0, 1), bump=0.6, rot=(0, 0, 0), stretch=(1, 1, 1))`
- `load(n, scale=1.0)`
- `text(s, at, size, m, rot, depth=0.01)`
- `box(lo, hi, m, b=0.004)`
- `lantern(at, r=0.17, h=0.4, red=True, power=16)`
- `room(tables=True, broken=True, ceil=True, mid=True)`
- `board(at=(0, -2.72, 1.06), yaw=0)`
- `light(night=0.05, key=True)`

## sets

[`films/a-regular-guy/film/sets.py`](films/a-regular-guy/film/sets.py) (in 11 films)

The country road (runs along X, the bike rides towards +X, the camera stays on the -Y side) and the city street with the shoe shop.

- `flat(x0, y0, x1, y1, z, m, name='flat')`
- `nz(x, y, s=0)`
- `ground_h(x, y)`
- `tint(m, g, s=1.0)`: re-tint leaves and grass towards a fresher green
- `inst(objs, pts, name='i')`
- `haze(name, col, k, sky=(0.52, 0.64, 0.8))`: far things: their colour washed towards the sky, cheap and flat
- `ridge(r0, h, m, seed, a0=0, a1=360)`
- `skyline(x0=520)`
- `sign(at, turn=0)`
- `country(x0=-12, x1=26, near=True, seed=3, signs=True, dense=1.0)`
- `sky(res, spp)`
- `poster(at, w=1.9, h=1.35, parent=None)`
- `flyer()`: hand-held sheet, 21 x 29 cm, picture side facing -Y, origin at the middle
- `city(shoes=None)`

## sets2

[`films/housewarming/film/sets2.py`](films/housewarming/film/sets2.py) (in 2 films)

MOOD LIGHTING: the front room, the hotel by night, its lobby, and everything that lights or does not light. home(), night(), lobby()

- `glb(n, at, turn=0, scale=1)`
- `world(col, k)`
- `imgmat(name, path, scale, rough=0.8, **k)`
- `paper(p, a, b, c, d_)`
- `bolt(P)`
- `disco(at, power, col=1.0, rate=14.0, size=6.0, name='disco')`: hundreds of coloured spots going round the room: a point light with a pattern. at(t) or a place
- `home(candle=0, door=False)`
- `candle(lit=False)`: in a brass holder with a ring; the wick ends at z=WICK
- `book(open_=False)`: A LOVELY BOOK, 17 x 24 cm. Closed: flat in X (width) and Z (height), front to -Y, middle at the origin. Open: lies back to -Y... the pages face +Y
- `matchbook(open_=0.0, name='THE GRAND', big=1.0)`: 5 x 5.6 cm, red, with a gold crown. Front to -Y, the origin in the middle of the bottom edge. open_: degrees the cover is folded back
- `match()`: one paper match, 5 cm along +Z, held at the origin
- `lighter()`: a plain gold petrol lighter, lid open; the flame starts at z=.062
- `torch()`: a plumber's blowtorch. Held round the bottle, the pipe points along -Y at z=.22
- `crate()`: what the snail took: a cardboard box, MATCHBOOKS on every side, not quite closed
- `neon(s, at, size, col, k=7.0, rot=(90, 0, 0))`
- `night()`
- `lobby(bowl=True, n=60, back=False)`
- `phone()`: the receiver of an old black telephone: held in the middle, the mouthpiece towards -Z
- `key_()`
- `clerk()`: the calmest person in the room: navy uniform, gold buttons, a pillbox cap

## shop

[`films/a-regular-guy/film/shop.py`](films/a-regular-guy/film/shop.py) (in 5 films)

Madame Hem's shop: a runway where the fitting rooms should be. build() makes the room. The runway runs along y, from the curtain at y=5.4 to its end at y=-2.2, 2.8 wide and .5 high. The counter is on the right, x=3.7..4.3, y=-4.4..-2.2; she stands behind it. The street is at y=-6.4.

- `planks(name, a, b, w=0.14, rough=0.42)`
- `area(at, look, size, e, col=(1, 1, 1), sy=None)`
- `shirt(m, s=1.0, seed=0, btn=True, name='shirt')`: a shirt on a hanger, seen from the front: x across, z down from the hook, thin in y; faces -y
- `rail(at, yaw, cols, seed=1, n=16, w=1.5, z=1.75)`: a rail of clothes hanging side by side, seen end-on from the front
- `curtain()`
- `chair(at, yaw)`
- `register()`: an old brass cash register with NO SALE flags; faces the shopkeeper's side. Returns (root, drawer, flag)
- `receipt(n=1.0)`: a strip of paper from the register over the edge of the counter to the floor; n = metres of it
- `umbrella(col=(0.02, 0.02, 0.025))`: opens with o['open'] through its shape key: origin in the hand, up is +z
- `water(k=0.62)`
- `tear(r=1.0)`: a drop, round below, pointed above, 1 m across at size 1; origin in its middle
- class `Flood(at, t0, v=5.2, level=0.95, crest=0.85)`, methods front, height, set: a ring of water running out from (x0,y0) over everything. set(t) rebuilds it; front(t) is its radius
- `signs(wet=False)`
- `build(people=True, shirts=True, counter=True, hang=(0, 1, 2, 3), sheer=1.0, dim=1.0)`: dim: 1 the shop; .3 the house lights go down and the runway comes up

## shotkit

[`films/dry-clean-only/film/shotkit.py`](films/dry-clean-only/film/shotkit.py) (in 7 films)

What the three shot lists share. 24 pictures a second, metres and seconds. Hands: H([outwards, forwards, up] from the middle of the chest, fingers, palm, grip).

- `P(**k)`
- class `Film(set_, **k)`

## shout

[`films/first-national-bank/film/shout.py`](films/first-national-bank/film/shout.py) (in 5 films)

shout.py ASSETS : Tony's lines as a man who sells pizza by shouting. Kokoro says them (free, on this computer), then the voice is pushed: higher and wider melody, a bright pressed tone, long vowels, a little overload.

- `push(v, lift, wide, hold)`: lift in semitones; wide: how much bigger the melody gets; hold=[(from,to,times longer)] in parts of the sentence

## shrimp

[`films/dry-clean-only/film/shrimp.py`](films/dry-clean-only/film/shrimp.py) (in 48 films)

Detective Shrimp: a cooked-pink shrimp's head and tail on a man in a belted trench coat and a fedora. Also his old nickel revolver. s=shrimp() -> a Folk (rig faces -Y, feet at s.ground, about 1.80 m to the crown of the hat). Shape keys on all head parts: aa ee oo mm ff gape (mouth), blink, frown (lids half down), shock (lids up), smile. g=revolver() -> mesh: origin in the palm, barrel along -Y, sights up +Z. MUZZLE is the end of the barrel. gun_matrix(actor,t) puts it in the right hand.

- `build()`
- `shell()`
- `tubes(paths, radii, sides=8)`: many tapering tubes in one mesh: paths (n,k,3), radii (n,k) -> verts, faces
- `spline(pts, k=26)`
- `shrimp(hat=True, wet=0, lady=False, shape=None, dress=None, neck=False, plain=False, drop=0.0)`
- `trouser(m, z)`: everything below z on the suit is dark trousers
- `coat(h, g_='outfit_toigo_male_double-breasted_suit', white=None, low=0.4)`: the long skirt of the trench coat, belt, buckle, epaulettes and a turned-up collar
- `tail(h, sk)`: a curled, ringed tail with a fan, coming out under the back of the coat
- `fedora(at, scale=1.0)`: brim at `at`, facing -Y
- `revolver(open_=False)`: open_=True gives (gun without its cylinder, cylinder about its own middle), for loading
- `gun_matrix(a, t)`
- `aim_hand(sh, target, ext=0.56, **k)`: right hand that points the revolver from about shoulder point sh at a target

## shrimpy

[`films/one-bomb/film/shrimpy.py`](films/one-bomb/film/shrimpy.py) (in 10 films)

Where this film meets part 1's detective: his arms, the revolver, and what its bullets do.

- `shrimp(shot)`
- `weight(d, t)`
- `kick(bangs, t)`
- `arms(shot, d, kw, X)`: left hand as the shot says; right hand hangs with the gun, or points it
- class `Gun(shot, a, bangs)`, methods m, muzzle, bake
- `size(w)`
- `crown(w, at, top, A, t1, fr, T, key)`: what lands on top of the pile
- `spaghetti(shot, A, ST, fr, T, TICK, mode, key, hide)`

## singer

[`films/i-dont-know/film/singer.py`](films/i-dont-know/film/singer.py) (in 5 films)

singer.py : makes Kokoro voices sing. S=Singers(KOKORO_FOLDER, {letter: voice}); S.sing(who, phonemes, midi note, seconds) puts one spoken syllable on one note with WORLD, S.shout(...) lifts a spoken line, track(...) lays a whole part. The method of Farty Boys and The Shrimp Dance.

- class `Singers(folder, voices)`, methods style, trim, spoken, ons, sing, part
- `mp3(path, v, peak=0.8)`
- `words(H, **k)`: adds to words.json, safely when several singers run at once
- `phrase(S, who, text, notes, at, speed=0.85, vib=0.35, rate=5.6, late=0.28, bleat=0.0, seed=0, cent=0, sib=2.2, glide=0.06)`: notes as in Singers.part -> samples, second at which they start, syllable times
- `phrases(S, who, P, at, N, late=0.0, **k)`: P: [(text, notes[, extra settings of phrase])]. late: seconds behind the beat

## skate

[`films/cant-stop-the-magic/film/skate.py`](films/cant-stop-the-magic/film/skate.py) (in 1 films)

skate.py : what Taco Shoes Guy does in the half-pipe, and everything that falls out of his shoes. on(s, y): fling for somebody whose soles are at s on the curve. air(C, turn): flying, C the middle of the body, turn a quaternion. Both take functions of the time.

- `stand_on(s, y=0.0, extra=Quaternion(), h=HB)`
- `fly(y0, fn)`: fn(t) -> (middle of the body, quaternion)
- `on(s, y=0.0, extra=None)`
- `crouch(d=0.2, w=0.2, toe=52, knee=0.9, twist=0.0, lean=0.0, ph=0.0, fw=0.0, lift=(0, 0))`: a skater's stance. d: how low, w: how far apart the feet are, toe: how far they point outwards
- `T_(fl, y=0.0, **k)`: Taco Shoes Guy
- `big(k)`
- `lie(o, x, y, r, k, sc)`
- `mess(R, n=120, x=(-3.6, 3.6), y=(-2.3, 2.3), seed=1, kinds=KIND, k=1.0)`: what has already landed
- class `Rain(R, L, k=1.0, slow=1.0, floor=True, g=G)`, methods tick: pieces in the air: L = [(second, place, speed, kind, seed)]. They fall, land on the ramp and stay
- `shed(R, where, t0, t1, rate=40, v=(0, 0, 0), spread=1.0, seed=3, kinds=KIND, k=1.0, jit=0.1, **kw)`: food coming off something: where(t) a place, or a list of them; v: a speed or f(t)
- `soles(R, w='t')`

## slime

[`films/dry-clean-only/film/slime.py`](films/dry-clean-only/film/slime.py) (in 11 films)

Everything that comes out of Business Meh: crusty tears, snot strings, bubbles, geysers, puddles, floods. The meshes are named runner_* and get new points before every picture (R.tick), so nothing is key-framed.

- `ev(v, t)`
- `snot(name='Snot', col=(0.4, 0.5, 0.045), dark=(0.17, 0.24, 0.012), light=(0.74, 0.74, 0.26), sc=26)`
- `tears()`
- `film_()`
- class `Dyn(name, n, F, m)`, methods set
- class `Tubes(name, n, k, m, sides=8)`, methods set: n round tubes of k rings
- `headm(a, t)`: head space of a figure (rest) to the world
- `app(M, P)`
- class `Weep(R, a, cry=0.0, snot_=0.0, hang=0.1, floor=-9.0, bubble=(), jet=0.0, jetn=None, seed=1, slow=lambda t: t, jetv=(3.2, 1.0))`, methods ends, tick, jets: amounts over time: cry (0..1.5 length of the tear tracks), hang (how long the strings get, metres), snot (0..1)
- class `Sheet(R, x0, x1, y0, y1, z, res, h, m=None, name='sheet', edge=False)`, methods tick: slime lying on something: h(X,Y,t) thickness in metres; where it is zero it hides just below the top
- `lumps(X, Y, t=0, s=1.0)`
- `pool(cs, th=0.012, wob=0.22)`: a puddle that grows out of several places: cs=[(x,y,radius over time)]
- `splat(at, nrm=(0, -1, 0), r=0.05, seed=0, m=None)`: a gob of it stuck on something (place in rest space, then h.rigid)

## snail

[`films/i-dont-know/film/snail.py`](films/i-dont-know/film/snail.py) (in 10 films)

The snail burglar: striped jersey, eye mask on his stalks, and somebody else's property where his shell should be. s=Snail(spec); s.bake(frames,T,vo) local axes: the head points to -Y, the floor is z=0; about 1.9 m long, eyes 1.12 m up

- `field()`
- `skin()`
- `path_s(P)`: how far along the jersey a point is, from the hump to the chin
- `ball(r, n=30, k=18, half=False)`
- class `Snail(d)`, methods stick, extras, pos, world, pose, mouth, eyes, bake
- `slime(sn, length, T, fr)`: the wet track behind him

## song

[`films/one-bomb/film/song.py`](films/one-bomb/film/song.py) (in 6 films)

song.py KOKORO_FOLDER : sings ONE BOMB with Kokoro and WORLD (the method of Farty Boys): each syllable is spoken once, then put on its note and its beat. Writes out/song.npz, vo/m_song.mp3 with its syllables in words.json for the lips (second 0 = beat 0), and one mp3 for the crowd.

- `spoken(who, ph)`
- `ons(who, ph)`
- `sing(who, ph, note, dur, prev=None, seed=0, shake=0.0)`
- `feat(S, e)`
- `dtw(A, B)`
- `phrase(who, U)`: the whole phrase said once in one breath, and where each syllable starts and where its vowel starts (in 5 ms steps)
- `singp(who, U, b0, up)`: the phrase again, with every vowel on its beat and every note in its place
- `split(U)`: phrases: a new one after every rest
- `track(who, parts)`

## songcheck

[`films/i-dont-know/film/songcheck.py`](films/i-dont-know/film/songcheck.py) (in 6 films)

songcheck.py LETTERS a-b ... : two speech recognisers listen to these singers (out/*_song.npy), one by one and all together, between these beats

- `hear(r, a)`

## spag

[`films/dry-clean-only/film/spag.py`](films/dry-clean-only/film/spag.py) (in 45 films)

Shot things turn to spaghetti. Spag(objects or points, at, t0) : the victim stands for a moment as itself, made of noodles, then slumps into a pile with sauce and meatballs. Call .tick(t) before every picture. .top(t) is the height of the pile, so a hat can land on it.

- `pasta()`
- `surface(objs, n=26000, seed=1)`: points spread over the skins of objects as they are now (world space)
- `heap(n, k, R, H, rg, step)`: n noodles lying in a mound: loops that follow its surface
- class `Spag(src, at, t0, R=0.52, H=0.3, n=520, k=40, rad=0.0058, hold=0.34, floor=0.0, seed=1, sides=6, meat=5, still=False, drop=1.0, spread=(0.12, 0.4), name='runner_spag')`, methods hgt, top, dome, basil, pos, skin, tick

## spans

[`films/mess-him-up/film/spans.py`](films/mess-him-up/film/spans.py) (in 1 films)

spans.py : where there is voice in every recording, from the loudness


## sprops

[`films/one-bomb/film/sprops.py`](films/one-bomb/film/sprops.py) (in 10 films)

Things: sushi, the knife, the carbine, and the poof.

- `join(objs, name)`
- `rice_mat()`
- `fish_mat(kind)`
- `grains(n, sampler, seed, L=0.0052, R=0.0014)`: n rice grains in one mesh
- `nigiri(kind='salmon')`
- `maki(kind='salmon')`
- `sushi(k)`
- `salmon_block()`
- `slab()`
- `knife()`
- `carbine()`
- `smoke_mat(i, tint)`
- class `Poof(at, t0, frames, fps=24, size=1.0, seed=0, slow=1.0, petals=46, smoke=True)`: a burst of magic smoke, cherry petals and gold sparks at a place and time

## stack

[`films/a-regular-guy/film/stack.py`](films/a-regular-guy/film/stack.py) (in 9 films)

The pancakes: Gus (bottom), Mabel, Jack, and little Dollar on top. Walter the waffle uses the same body. Each one is soft: opening the mouth lifts its front, and everybody above rides along. Fronts face -Y; origin at the bottom centre.

- `nodes(m)`
- `cake_mat(name, rim=(0.8, 0.5, 0.2), brown=(0.4, 0.145, 0.034), dark=(0.2, 0.06, 0.014), lid=False)`
- class `Cake(who)`, methods shape, slope, lift, pockets, eyes, pose, top

## staff

[`films/business-meh/film/staff.py`](films/business-meh/film/staff.py) (in 2 films)

Dylan (17, checked out) and Brenda (manager, 23 years of this), and customers' legs.

- `tag(h, name, sub=None)`
- `dylan()`
- `brenda()`
- `customer()`

## sticks

[`films/one-bomb/film/sticks.py`](films/one-bomb/film/sticks.py) (in 36 films)

sticks.py out.png clip[:t0:t1] ... : stick-figure strips, 14 poses each, with times in seconds


## store

[`films/arms-length/film/store.py`](films/arms-length/film/store.py) (in 2 films)

MEGA MART: the returns desk, the wall of things people brought back, and the aisles behind the queue.

- `floor()`
- `shelf(x, y0, y1, face, seed, rows=4, d=0.42)`: a run of supermarket shelving along y, stocked with boxes; face +1 looks along +x
- `sign(txt, at, size, w, h, col, ink, emit=0, rz=0, th=0.05)`
- `returns()`: shelves behind Todd
- `counter()`
- `lights(on=1.0)`
- `build(near=True, far=True)`

## storypdf

[`films/one-bomb/film/storypdf.py`](films/one-bomb/film/storypdf.py) (in 1 films)

storypdf.py OUT.pdf : the storyboard to read on a phone, two shots a page, large text


## street

[`films/dry-clean-only/film/street.py`](films/dry-clean-only/film/street.py) (in 53 films)

The Rug Exchange, its ticker, the road with a real hole in it, rugs, snack bags and Cheetos.

- `rug_png(seed, cols, name, w=1200, h=760)`
- `rug_mat(name, cols, seed)`
- class `Rug(cx, cy)`, methods warp, at, fringe: a rug that can be dragged into a hole; shape keys, one per frame
- `baked(ob, fr, fn)`: one shape key per frame, so motion blur works on hand-computed meshes
- `linear(idb)`
- `ticker_png(k)`
- `ticker(x0, x1, z0, z1, y, fps, fr, t0, speed=1.1)`
- `street(fps, fr, t0=0)`
- `bag_png()`
- `bag_mesh(full=1.0, opened=True)`
- `puff_mesh(seed=0)`
- `litter(nbags, seed=2, mat=True, runner=False)`: empty bags and dropped Cheetos, clear of the tatami, the hole and the long rug

## strip

[`films/one-bomb/film/strip.py`](films/one-bomb/film/strip.py) (in 6 films)

strip.py OUT SHOTS... : 7 pictures across, at every 1/4 s


## strips

[`films/i-dont-know/film/strips.py`](films/i-dont-know/film/strips.py) (in 1 films)

strips.py OUT.jpg S01 S02 ... : the test pictures of each shot, in order, to judge the movement


## strut

[`films/not-beans/film/strut.py`](films/not-beans/film/strut.py) (in 1 films)

strut.py : the Zebra's own music, a 1980s strut in E minor, as it was played in Nobody in My House. from strut import *

- `pluck(m, d, br=0.5, dec=0.9965)`
- `vibes(m, d=1.4)`
- `snap()`
- `hat(l=0.05)`
- `saw(f, L)`
- `sbass(m, d)`
- `kik()`
- `snr()`
- `clav(m, d=0.16, w=1200)`
- `brass(ms, d, g=1.0)`
- `lead(m, d)`
- `groove(L, bpm=102, mel=1, br=1, dr=1, cl=1, start=0)`
- `chase(L, bpm=164, up=0)`
- `lay(x, a, g, i=0.01, o=0.05)`
- `stab(t, ms=(52, 58, 64, 70), g=0.26, d=0.5)`

## supers

[`films/dry-clean-only/film/supers.py`](films/dry-clean-only/film/supers.py) (in 16 films)

The words on the picture, as a local TV ad would set them. draw(im,sup,t) -> im with the words that show at t.

- `words(d, cx, y, txt, fnt, fill, edge, w)`
- `draw(im, sup, t)`

## sushi

[`films/well-well-well/film/sushi.py`](films/well-well-well/film/sushi.py) (in 5 films)

Things: sushi, the knife, the carbine, and the poof.

- `join(objs, name)`
- `rice_mat()`
- `fish_mat(kind)`
- `grains(n, sampler, seed, L=0.0052, R=0.0014)`: n rice grains in one mesh
- `nigiri(kind='salmon')`
- `maki(kind='salmon')`
- `sushi(k)`
- `salmon_block()`
- `slab()`
- `knife()`
- `carbine()`
- `smoke_mat(i, tint)`
- class `Poof(at, t0, frames, fps=24, size=1.0, seed=0, slow=1.0, petals=46, smoke=True)`: a burst of magic smoke, cherry petals and gold sparks at a place and time

## takes

[`films/lunch-ends-at-two/film/takes.py`](films/lunch-ends-at-two/film/takes.py) (in 1 films)

takes.py: records the final takes, polishes them, and makes the cuckoo. Writes vo/NAME.mp3, each as long as words.json says, so the lips still fit

- `save(n, a)`
- `pipe(notes, air=0.05, seed=5)`: a cuckoo clock: two little organ pipes and a puff of air. No voice, so no words. notes = (start, length, Hz, loudness)

## titleboard

[`films/cant-stop-the-magic/film/titleboard.py`](films/cant-stop-the-magic/film/titleboard.py) (in 1 films)


## tmg

[`films/farty-boys-promo/film/tmg.py`](films/farty-boys-promo/film/tmg.py) (in 4 films)

tmg.py : when each line ends in its shot, and what is too close


## toad

[`films/mood-lighting/film/toad.py`](films/mood-lighting/film/toad.py) (in 1 films)

Disco Toad: the head of the Yakuza Frogs (frogs.py), with real warts, and mirror tiles all over him. toad() -> person; toad().tw(frames,T): the tiles twinkle

- `mline(y)`
- `build()`
- `skin(kind)`
- `eye_mat(kind)`
- `ball(r, half=False, n=36, k=22)`
- `frog(kind)`
- `mirror()`
- `lay_tiles(C, N_, size, r, gap=1.22, keep=None, order=None)`: points C with normals N_: picks some that do not touch, and gives each four corners. Returns index, offsets
- `paint(ob, n, r)`
- `normals(v, F)`
- `patchy(v, s, seed)`
- `tiles(h)`
- `twinkle(h, fr, T, rate=0.55)`
- `toad()`

## toppings

[`films/dry-clean-only/film/toppings.py`](films/dry-clean-only/film/toppings.py) (in 21 films)

Everything they try on. Each maker returns objects placed in the frame of Jack's top (tj) or Dollar's top (td); z=0 is the surface.

- `par(o, e)`
- `sweep(P, W, H, m, up=(0, 0, 1), n=14, name='sweep', mats=None, pick=None, caps=True)`: a tube along P; half width W, half height H (lists)
- `prof(s, R, T, th=0.0)`: walk outwards over the top and down the side; s metres from the middle -> point (r,z) and outward normal
- `sauce(m, seed, R=RJ, T=TJ, base=0.8, drips=((0.72, 0.05), (-0.8, 0.038), (1.5, 0.06), (-1.6, 0.05), (2.4, 0.07), (-2.5, 0.055), (3.1, 0.05)), thick=0.0034, r0=0.0, name='sauce', wd=0.105)`
- `flat_ring(m, r, w=0.006, h=0.004, z=0.003, wob=0.35, turns=1, seed=1, ph=0, name='rope')`: a squeezed line that wanders round Dollar
- `dollop(m, r=0.02, h=0.026, turns=3.2, z=0, name='dollop', mats=None, pick=None)`
- `syrup(tj, td)`
- `hotdog(tj, td)`
- `sardine(path, seed=0, L=0.115)`: a small silver fish along a path, head at the start
- `fish(path, up, parent, seed=0)`
- `hang(th, R, T, s0, s1, h=0.0075, n=26)`: a path over the edge: from s1 (down the side) back up to s0 on top
- `sardines(tj, td)`
- `chili(m, g, L=0.075, r=0.0085, bend=0.5, seed=0)`
- `chilies(tj, td)`
- `toothpaste(tj, td)`
- `sock(tj, td)`: one gym sock, worn, laid over the top: the cuff down one side, the foot down the other
- `raisin_mesh(i)`
- `raisin_spots()`: where they come to rest: ('d' on Dollar | 'j' on Jack | 'p' on the plate or counter, position)

## town

[`films/one-bomb/film/town.py`](films/one-bomb/film/town.py) (in 8 films)

Main Street: BAKERY, FIRE EXTINGUISHERS, ICE, FIREWORKS ... street(); engine(at,yaw); balloons, banner, cake.

- `street(opening=True, ruin=False, face=False)`
- `banner(s='GRAND OPENING')`: hangs under the awning
- `balloon(col, i)`
- `engine(at=(0, 0), yaw=0)`: a fire engine, 7.6 m, nose towards +X
- `cake(soggy=False)`: on a plate, z=0 under the plate; one candle

## tracksuit

[`films/dry-clean-only/film/tracksuit.py`](films/dry-clean-only/film/tracksuit.py) (in 1 films)

The tracksuit of Tracksuit Suits for people of the folk kind (Pig Man, Cheeto Clown). The cloth is the eel's own (toigo's CC0 sweater and harem pants for MakeHuman) from the avatar workspace; it is repacked once into the format people.py reads. dress=DRESS gives a Folk the two pieces; finish(h,colour) adds stripes, zip, cuffs and a collar.

- `pack(out, item)`
- `packs()`
- `plain(s, name, meta)`
- `finish(h, m, ease=0.006, collar=True)`: m: a material made by trk.suit

## trap

[`films/bear-trap/film/trap.py`](films/bear-trap/film/trap.py) (in 1 films)

BEAR TRAP: the Gummy Bear Emporium at night, a cage, one gummy bear, and Dry Eye Eel. Two sets: 'trap' (the shop of gum.py with the trap in it) and 'think' (what they see when they close their eyes). Everything that is not the guy moves in Live.tick, as a number or f(t): world: poster angle flap=f(t); cage=height of the cage above the floor; door=degrees open; lock=1 on the door, 0 gone, or the second it falls off; bait=second it is eaten (None: no bait, -1: eaten); jar=dict(at=, level=0..1, key=(x,y,z,turn) inside it) or None; key=f(t,A,E) -> Matrix of the key, or None; rope=1; stool=1; cushion bear colour shot eel=f(t,E,X) -> arguments of E.done(), after it has put his body somewhere (here: stand, dive, walk, neck)

- `pathv(k, t)`: [(time, (x,y,z)),...] with soft stops
- `brass()`
- `cage()`: a bird cage for somebody tall. Origin in the middle of its floor; the door is a second object, hinged at its back edge
- `padlock()`: hangs on the door; the keyhole looks at +X. Origin in the middle of its body
- `bigkey(s=1.0)`: points at -Y: the bow is at the origin, the bit 12 cm in front
- `fill(level)`
- `bigjar()`: the last jar: wide, open at the top
- `pedestal(col)`
- `stoolo(at)`
- `eyaw(a, b)`
- `stand(E, x=CX, y=-0.6, yaw=0, lean=0, z=0.0)`
- `leg(s, k, ank, pitch=0, pole=(0, -1, 0.1))`
- `walk(s, x, y, yaw, d, L=0.62, lift=0.08, drop=0.035, lean=4, amp=1, twist=5)`: his walk from Blind Spot, on a flat floor: body at (x,y) after distance d along yaw
- `dive(E, u)`: through the hole, feet last, and up on his feet. u 0..1; lands at y=1.55
- `talk(shot, who='e')`
- `blink(t, at)`
- class `Cyl(m, r=0.011)`, methods put
- `show(e, on)`
- class `Live(shot, A)`, methods wheel, tick, mouthkey
- `nightshop(W)`
- `think(W)`: black, and a perfect gummy bear. cols=[(colour, x, second it lands or None)]
- `place(shot, fr, T, key, hide, THING, TICK)`
- `extras(shot, A, fr, T, key, hide, THING, TICK)`
- `guy(d)`: the man in the loud shirt; he can also close one eye at a time ('wink')
- class `Path(pts, soft=0.1)`, methods at, dir, via, head: a smooth line through points, by metres. head(s): the skull s metres along it, looking along it, and the neck behind it on the same line

## trk

[`films/dry-clean-only/film/trk.py`](films/dry-clean-only/film/trk.py) (in 2 films)

TRACKSUIT SUITS, a commercial: the shop, its stolen gummy bears, and three who are not from the same studio. Tracksuit Crab (crab.py) and Dry Eye Eel (dryeel.py) come from the avatar films; Shrimp Detective is his usual head on a body in a tracksuit. A shot gives crab=f(t)->Crab.pose arguments, eel=f(t,E)->(put, hands, done arguments), shr=f(t)->dict. They move their own meshes, so everything happens in Live.tick.

- `eelmod()`
- `suit(c)`: the eel's own tracksuit cloth in another colour
- class `Stub(h)`
- `body(c, skin=None)`: somebody in a tracksuit, without a head
- `frozen(obs, name)`: objects as they are now -> one mesh
- `kill(b)`
- `new(n, me, M=None, m=None)`
- `gum()`
- `glass()`
- `fill(level, size=0.058)`: bears in a jar, up to a height, as one mesh
- `join(O)`
- `jar(level=1.0, lid=True, label=True)`: a fat glass jar from next door. The label faces -Y
- `rackmesh()`: one tracksuit on a hanger: top and trousers, arms down, flat
- `hanger(M)`
- `rail(x0, x1, y, z, cols, gap=0.17, turn=78, seed=1, legs=True)`
- `mannequin(x, c, yaw)`
- `hole()`: the way into the shop next door
- `shop(W)`
- `dream(W)`
- class `Shr()`, methods tick
- class `Zip(cam_at, look, t0, t1, c='orange')`, methods w, tick
- `place(shot, fr, T, key, hide, THING, TICK)`
- `extras(shot, A, fr, T, key, hide, THING, TICK)`
- class `Drape(at, k, top, dz=0.0, flip=False)`, methods put: the crab's empty tracksuit: falls flat and then lies over the heap
- class `Noodles(k)`, methods tick: a few noodles hanging out of the eel's mouth, going in

## troupe

[`films/dry-clean-only/film/troupe.py`](films/dry-clean-only/film/troupe.py) (in 56 films)

The skater and the teller (the eel is in eel.py).

- `feet_hide(s)`
- `tint_hair(h, a, b, pos=0.5)`
- `cfg(**k)`
- `guy(tacos=True, both=False)`: tacos: he wears them. both: bare feet are there as well, ready for when the tacos are gone
- `slim(h, k=(0.84, 0.9, 0.86), back=0.004)`: a slightly smaller set of teeth, so the gums stay inside the cheeks when he shouts
- `teller()`

## under

[`films/rug-pull-3/rug3/under.py`](films/rug-pull-3/rug3/under.py) (in 1 films)

Under the street: the brick tunnel, the puzzle door, the Omega Thread, and the heaps of bags and rugs.

- `world(c=(0.02, 0.026, 0.04))`
- `point(at, watts, col=(1, 0.62, 0.3), r=0.06)`
- `area(at, to, watts, size, col)`
- `glow(name, col, e)`
- `key(idb, path, fn, fr, fps)`
- `litter(n, c, r0, r1, seed=1, avoid=())`
- `tunnel()`
- `split(ob, side)`: the half of a mesh left (-1) or right (1) of the middle
- `text_mesh(s, at, size, m, depth, align='CENTER')`
- `chamber(fr, fps, door=0.0, solved=None, thread=True, gold=1.0, lanterns=125)`: door: 0 shut .. 1 open, number or function of time; solved: when the ? turns into a 0
- `hang(xy, w, z0, z1, m, name='banner')`
- class `Thread(path, m, fr, fps, r=0.0075)`, methods at: a glowing thread along path(t), a list of control points
- `plateau(c, R, H)`
- `bag_heap(c, R, H, n, seed)`
- `rug_heap(z, L, ms, seed=3)`: rugs draped over the height function z; L: (x,y,turn)
- `maths(center, cam, fr, fps, on, drop=None, seed=2)`: symbols circling their head; on(t) 0..1 how many are lit; after drop they fall and go out

## unicorn

[`films/not-beans/film/unicorn.py`](films/not-beans/film/unicorn.py) (in 3 films)

Runtime unicorn: poses it (gallop, stop, stand, nod), grows mane and tail, and bakes to shape keys so motion blur works.

- `rx(a)`
- `rz(a)`
- `orth(R)`
- `sm(x)`
- `gallop(ph)`: global rotations and trunk position at stride phase ph (0..1)
- `aim(b, ang)`: global rotation (about x) that turns bone b's rest direction to `ang` degrees from straight down, + = forward
- `stand(neck=14, head=6, yaw=0, lift=0, shift=0.0)`
- `joints(R, root)`
- `low(R, J)`
- `blend(A, Bp, w)`: blend two poses joint by joint
- `grounded(p)`
- `skin(P0, W, p)`
- `body(p)`
- `frame_of(p, b)`
- `bust(q)`
- class `Hair(roots, W, lengths, dirs, bones, seg=9, seed=1, rad=0.0011, stiff=0.35, curl=0.012, soft=26, lock=26)`, methods rest, step, tubes, faces
- `nearW(p)`
- `make_hair(rng=np.random.default_rng(3), dens=1.0)`
- `horn_mesh()`
- `eye_mesh(sx)`
- `mat(name, **k)`
- `coat()`
- `hairmat(name)`
- `tint_body()`
- `obj(name, v, f, m, tint=None, smooth=True)`
- `bake_keys(o, frames, seq)`: one shape key per frame, cross-faded linearly
- `fcurves(idb)`
- class `Unicorn(fn, fps, frames, dens=1.0, warm=1.2)`, methods collide: poses: function t -> (pose, xyz, heading degrees, air speed). Baked in world space.

## unicorn_build

[`films/mane-street/film/unicorn_build.py`](films/mane-street/film/unicorn_build.py) (in 1 films)

Builds the unicorn once (mesh, weights, joints, gallop) and stores it in unicorn.npz. Body and gallop: Mirada, ROME / 3 Dreams of Black (Apache-2.0). Head and neck sculpt: Poly Haven horse_head (CC0).

- `segd(P, a, b)`
- `dists(P)`
- `kabsch(P, Q, w)`
- `turn(a, b)`
- `mk(n, v, f)`
- `ev(o)`
- `bust(p)`
- `soft(P, lowlab, k=6)`

## uniform

[`films/dry-clean-only/film/uniform.py`](films/dry-clean-only/film/uniform.py) (in 46 films)

Everybody who catches the frogs, and everybody who loses a wallet behind them. MAKE[letter]() o border officer, c cop, l mall cop, s security guard, n Nana; victims: m tourist, v shopper, w office man, x gym man, y mall kid's dad

- `cap(h, col, band=(0.02, 0.02, 0.025), bill=True, k=1.0)`: a peaked cap
- `helmet(h, col=(0.85, 0.86, 0.88))`
- `dress(h, g, chest, ink=(1.0, 0.75, 0.12), back=None, belt=True, radio=True, badge=True, size=0.036)`: badge, name strip, belt with pouches and a radio on the shoulder
- `man(eth, old, weight, skin, hair, garment, col, eyes='eyes_brown.png', brow='eyebrows_eyebrow003', extra={}, base={}, shoes=(0.015, 0.015, 0.017), muscle='average', fem=False, **k)`
- `border()`
- `cop()`
- `mallcop()`
- `guard()`
- `shopper()`
- `office()`
- `gym()`

## units

[`films/the-bowl/bowl/units.py`](films/the-bowl/bowl/units.py) (in 1 films)

Every rider with their ride. A Unit hangs under one empty that follows the wall; inside it the rider's front is -Y and up is +Z.

- `put(o, f, M, s=1.0, scale=True)`
- `show(o, f, on)`
- `fist(p, sx, d=(-0.75, -0.55, -0.35), n=(-0.25, -0.15, -1), grip=62, pole=(0.55, 0.35, -0.75), M=I4, **k)`: a hand closed round something at p
- `moto_pose(person, lean=16, hands=(1, 1), **k)`: riding an old motorcycle
- `tub_pose(x=0, y=0.3, z=0.36, lean=-4, **k)`: sitting low with the legs out in front
- class `Unit(path, fr, **k)`, methods add, own, veh, pt, look
- `wall(th0, w, s, h=0.0, bob=0.012, ph=0.0, yaw=None, roll=1.5)`: path round the bowl: start angle, radians per second, metres up the surface
- `behind(path, t, d, x=0.0, h=0.0)`: matrix, in the unit's own space, of a place d metres further back along the wall
- class `Clown()`, methods make
- class `Pig()`, methods make
- class `Gamer()`, methods make
- class `Uni()`, methods make
- class `Snake()`, methods make, tail_at: the manhole man. k: tail(t,s) -> list of control points from the tail's tip to his waist, in unit space
- `make_chef()`
- class `Chef()`, methods make: stands on the saddle with folded arms, as if it were a garden
- class `Bike()`, methods make
- `beast(n, parent, fr, scale=None, hop=0.1, rate=2.6, ph=0.0, at=(0, 0, 0))`: a trotting animal: hops and pitches, with its head bobbing. returns (object, top(y) height of its back)
- class `Rig()`, methods make: FBI motorcycle and sidecar, or the animals they turn into. k: agents=(driver, passenger), beasts=None | ('llama','duck'), grab
- `ox(parent, fr)`
- class `Fed()`, methods make
- `megaphone()`: bell towards -Y, handle down through the origin

## v3

[`films/dry-clean-only/film/v3.py`](films/dry-clean-only/film/v3.py) (in 7 films)

THE VOLUME 3 COMMERCIALS: Melikoi's office with a statue in it, Doreen's Diner, and Sole Mates Shoes, a shop that sells single shoes. MAKE[letter](d) builds a person: s Shrimp Detective, m Melikoi (cook=1: in a paper hat), c the client with the pearls, h her husband, d Doreen, t the trucker, g Granny, p Pig Man, v the shoe salesman. place(shot,...) builds a set, extras(shot,...) plays the props.

- `view()`
- `words(s, at, size, m, rot=(90, 0, 0), font=FAT, depth=0.0)`
- `under(o, e)`
- `heart(w, d, m, name='heart')`
- `shoe_mat(side)`: red glitter on one foot, a white sock on the other
- `buckle(w=0.05)`
- `one_shoe(h, side='Right')`
- `shoe(h=None)`: the red shoe on its own: heel at the origin, toe towards -Y, sole on z=0
- `melikoi(d)`
- `hero(d)`
- `husband(d)`
- `skirt(h)`: a long tweed skirt, closed underneath, that hangs from her hips
- `granny(d)`
- `pig(d)`
- `trucker(d)`
- `client(d)`
- `seller(d)`: he believes in love. Pink suit, heart in the buttonhole, and he has been crying since 1994
- `doreen(d)`
- `sit(t, s, G_, P)`
- `book(at, yaw=0.16, back=-0.06, s=1.0)`: Volume 3. film/cover-3.png is the front of its cover
- `lair(W)`
- `handbag()`: red, with a gold clasp. Stands on z=0
- `magnifier(big=0.06)`: held at his eye: a rim, a handle, and the enormous eye behind the glass. Origin in the middle of the glass, faces -Y, handle down -Z
- `sign(M, x0, x1, z0, z1, L)`
- `diner(view_)`
- `pancakes(n=5, honey=1.0)`: a stack on a plate, origin under the plate
- `hon()`
- `pool(z, R, seed=2, drip=1)`: honey lying on top of a stack and running down the side
- `web(a, b, c, n=8, k=9, r=0.001)`: a cobweb in the corner a, stretched between a-b and a-c
- `menu()`: a big menu that opens like a book. Origin at the bottom of the fold, faces -Y
- `shoebox(cols=0, lid=True, label='SINGLE', open_=False)`: origin in the middle of the bottom, label towards -Y
- `shop(W)`
- `curtain(m, x0, x1, z1, y, n=60, fold=0.028, k=7.0)`
- `spotl(at, to, w, deg=34, col=(1, 0.93, 0.84))`
- `heart_tag(txt='SINGLE')`: a paper heart on a string
- `rose()`
- `KEEP_heart()`
- `place(shot, fr, T, key, hide, THING, TICK)`
- `headm(a, t)`
- `ev(v, t)`
- `facing(at, yaw=0, p=0, r=0, s=1.0)`
- `extras(shot, A, fr, T, key, hide, THING, TICK)`
- `solved()`: a case file, stamped
- `cup()`
- `pad()`
- `pot()`

## veh

[`films/dry-clean-only/film/veh.py`](films/dry-clean-only/film/veh.py) (in 30 films)

Things to ride, in metres, front towards -Y, wheels on z=0. Each is a class with .root (an empty) and .roll(frame, metres).

- `M_(n, *a, **k)`
- `chrome()`
- `black()`
- `rubber()`
- `paint(n, c, r=0.22)`
- `text(s, at, size, m, rot, parent, ext=0.002)`
- `wheel(at, R, w, parent, spokes=0, hub=0.3)`: tyre, rim, and spokes or a dish
- `arch(at, R, w, a0, a1, m, parent, lip=0.03)`: a mudguard
- `hull(y0, y1, W, ZT, ZB, m, parent, cock=None, inner=None, ny=90, nx=44, crown=0.05, e=0.5, name='hull')`: a car or sidecar body: W, ZT, ZB are functions of u (0 front .. 1 back); cock=(ya,yb,inset,floor z) sinks an open cockpit
- class `Veh()`, methods roll, objs
- class `Moto(col=(0.55, 0.02, 0.02), name='red', tag=None)`, methods build: an old wall-of-death twin
- class `Sidecar(col, name, tag=None)`, methods build: sits at the rider's right (-X); its own origin is the middle of the motorcycle
- class `Car(kind)`, methods build: an open car. L, W, H scale it; the small one belongs to the clown
- `flash(car, fr, fps=24)`: red and blue take turns

## vo3

[`films/bear-trap/film/vo3.py`](films/bear-trap/film/vo3.py) (in 5 films)

vo3.py KOKORO_DIR : every voice in the three Volume 3 commercials. Melikoi (m1-m7) and Shrimp Detective (s1-s3) are ElevenLabs recordings, cut at the pauses; Doreen (d1-d6, her own voice) and the shoe salesman (v1-v5) are Kokoro. Writes vo/NAME.mp3 and words.json

- `raw(f, af='')`
- `save(n, P, polish='n')`: P: [(gap before, sound, words)]
- `ends(y, a=0.006, b=0.03)`
- `tempo(y, r)`
- `cut(y, th)`
- `say(txt, st, sp, pitch=0.0)`
- `weep(v, lift, wide, hold, vib=0.022)`: louder, higher, with a wobble in it and a sob at the front of the long vowels

## vo_dco

[`films/dry-clean-only/film/vo_dco.py`](films/dry-clean-only/film/vo_dco.py) (in 1 films)

vo_dco.py KOKORO_DIR [lines] : the voices of DRY CLEAN ONLY, all free Kokoro voices. Tracksuit Crab (c) and Dry Eye Eel (e) as in the commercial (bm_lewis at their two pitches); Pig Man (p) and Granny (g) from models/voices-kokoro.json. Writes vo/NAME.mp3 and words.json

- `cut(y, th=0.02)`
- `last(v)`
- `say(w, txt, sp, carrier=None)`

## vo_trap

[`films/bear-trap/film/vo_trap.py`](films/bear-trap/film/vo_trap.py) (in 1 films)

vo_trap.py KOKORO_DIR [lines] : the voices of Bear Trap, both made with Kokoro. Dry Eye Eel (e..) is bm_lewis, slow and 1.3 semitones down, as in Tracksuit Suits. The guy (y..) is the mix he has in the Gummy Bear Emporium commercial. Writes vo/NAME.mp3 and words.json

- `eel(txt, sp, pitch=-1.3)`
- `crisp(v, c)`: Kokoro lets a short word ring on, and it is heard as 'limes', 'greens', 'show me in': c seconds off the end, the length stays

## vo_trk

[`films/tracksuit-suits/film/vo_trk.py`](films/tracksuit-suits/film/vo_trk.py) (in 1 films)

vo_trk.py KOKORO_DIR [lines] : the voices of the Tracksuit Suits commercial. Tracksuit Crab (c1-c5) and Dry Eye Eel (e1-e4): Kokoro bm_lewis at their own two pitches, as in their films. Shrimp Detective (s1) is ElevenLabs, see README. Writes vo/NAME.mp3 and words.json

- `cut(y, th=0.02)`
- `say(txt, sp, pitch)`

## vog

[`films/bear-trap/film/vog.py`](films/bear-trap/film/vog.py) (in 2 films)

vog.py KOKORO_DIR [lines] : the voices of the Gummy Bear Emporium. The guy (y1-y6) is Kokoro; Shrimp Detective (s1, s2) is ElevenLabs, cut from src/shrimp_gum.mp3. Writes vo/NAME.mp3 and words.json. Only the tools of vo3.py are used, not its lines.


## voice

[`films/bear-trap/film/voice.py`](films/bear-trap/film/voice.py) (in 7 films)

voice.py: the same polish for every spoken line: less mud, more consonants, even loudness

- `eq(a, sr, pts)`
- `env(a, sr, att, rel)`: a level follower, in steps of one millisecond
- `level(a)`
- `polish(a, sr, who)`

## voices

[`films/i-dont-know/film/voices.py`](films/i-dont-know/film/voices.py) (in 13 films)

voices.py KOKORO_FOLDER [names] : the spoken lines of I Don't Know, made with Kokoro.

- `clean(s)`
- `style(K, v)`: 'a+b' an even blend, 'a*.6+b*.4' not
- `say(K, parts, voice, speed, pitch)`: parts: words, or a number of seconds of silence -> samples and [start, end, words]

## void

[`films/living-records/film/void.py`](films/living-records/film/void.py) (in 2 films)

void.py : Vice Principal Void, a person-shaped hole with a bun, half-moon glasses and a very long finger. Behind the outline there is nothing, and in the nothing there are stars. v=Void(R, at=(x,y), yaw=0, rise=1, head=(forward,side,down), look=place, ...) : every argument a number, a list of [second, value] or a function of the time. The whole body is computed for each picture (R.TICK), nothing is keyed. hole(R,at,open) is the way to the shadow dimension; fall() and lift() take somebody down and up again; hollow() is what comes back.

- `dark(name='Void', rim=1.0, sun=False, stars=1.0)`: black, with stars that do not move when it does: a window, not a surface. sun: what is behind it after a holiday
- `ring_z()`
- `tubev(P, R, n, ref=(0, 0, 1))`: rings of a tube through points
- `tubef(m, n, b)`
- class `Void(R, at=(0, 0), yaw=0.0, z=0.0, rise=1.0, head=(0, 0, 0), look=None, lid=0.42, low=0.12, brow=0.55, eyes=1.0, gaze=(0, 0), hands=None, mouth='v', frown=0.5, roll=0.0, sun=False, size=1.0, wide=0.0, letter='v', lips=1.0)`, methods g, frame, world, mouth, hand, verts, armv, faces, upd
- `hole(R, at, open_, r=0.52, z=0.006, sun=False)`: open_: 0..1 over the time
- `fall(t0, then=None, depth=2.6)`: down the hole at t0: a short look at the camera, then gravity. then=(t1, seconds): and up again, like a lift
- `lift(t1, d=1.0, depth=2.6)`
- `hollow(R, objs, k, eyes=())`: k: 0 as before .. 1 grey, with the dark behind the eyes. objs: everything that belongs to the person

## vor

[`films/a-regular-guy/film/vor.py`](films/a-regular-guy/film/vor.py) (in 1 films)

vor.py KOKORO_DIR [voice_b64spec] : the regular guy's lines. Kokoro, nobody else speaks. Writes vo/NAME.mp3 and words.json. each part: (gap before, words, speed, semitones up, widen the tune)

- `say(t, sp, li, wi)`

## wash

[`films/off-the-table/film/wash.py`](films/off-the-table/film/wash.py) (in 1 films)

OFF THE TABLE: what is offered, and what washes it away. card(): a folded card that stands up; plate(): a name plate; lamp(): his lamp, with its price tag; house(): the Zebra's house, the real one, small enough for a table; Curtain: slime running off the front edge; lot(): where the house used to be.

- `card(lines, w=0.27, h=0.185, cross=None)`: lines=[(text, z, size, 'k' or 'r')]; the same on both sides. The foot is at z=0, it faces -Y
- `plate(t1, t2=None, w=0.46)`
- `lamp(tag='FOR SALE', k=0.62)`
- `siding(name, col, pitch=0.17)`: boards, measured on the thing itself, so that they move with it
- `gable(x0, x1, y0, y1, z, rise, m, over=0.35)`
- `window(x, y, z, w, h, glow, tr)`
- `neon(txt, at, size, col, emit=7)`
- `house(k=0.078)`: the front of it is as in Nobody in My House; the middle of its floor is the origin, and it faces -Y
- `money(n=7, seed=1)`: a raft of bundles
- class `Curtain(R, amount, x0=TX0 + 0.02, x1=TX1 - 0.02, res=0.0075, rows=80, y=-TY - 0.004, top=TZ + 0.006, m=None)`, methods tick: slime running down from the front edge of the table to the floor. amount(X,t): 0..1 along the edge
- `sky()`
- `lot(plot=True)`: his front garden, exactly as it was, and a rectangle where the house stood

## wear

[`films/a-regular-guy/film/wear.py`](films/a-regular-guy/film/wear.py) (in 5 films)

Everything they try on. cyc(look), wit(look) -> a dressed person; hem() the shopkeeper; dummy() a shop-window mannequin. looks: tunic (his own, with a stain), white, floral, work, zebra, neck (turtleneck), rain, clean (his own again)

- `shiny(col, rough=0.16)`: a wet-look plastic coat
- `rib(name, col, n=70, k=1.0)`: rib knit: runs up and down round a tube (attribute 'rest')
- `tube(rows, m, name, n=64, cy=0.0, shapes=None)`: rows: [(z, rx, ry, y offset)] -> a sock of a mesh round the head; shapes {name: rows}
- `keys(o, sh)`
- `folds(rows, k=0.006, every=0.045)`: a pushed-down knit: soft rolls
- `hat_souwester(h, c, rx, ry, top, name='rainhat')`: a yellow rain hat with a long back brim; c = middle of its rim
- `garment_front(h, g)`
- `stain(h, g, L, seed=1, k=1.15)`: slices of pastrami and a brown smear stuck on the chest of garment g: L=[(x,z,turn)] from the middle of the chest
- `smear(h, part, spots, col=(0.3, 0.1, 0.05), r=0.09)`: old gravy-brown patches in the cloth itself; spots in rest space (x,z) from the chest
- `knit(col)`: the plain sweater and jeans, with the picture on the chest gone and the wool cream
- `fedora(h, c, k, name='fedora', col=(0.62, 0.44, 0.24))`
- `trim(o, z)`: what is under the hat is under the hat
- `cyc(look)`
- `clear(name, col=(1, 1, 1), k=0.1, rough=0.03)`: see-through plastic: mostly transparent, shiny at the edges
- `goggle(h, up=0)`: one very large lens on a strap; up: pushed up onto the forehead, degrees
- `wit(look)`
- `hem()`: Madame Hem: tall, black, a tape measure, not impressed
- `dummy(dress=None, col=(0.86, 0.84, 0.8))`: a shop-window mannequin without a face

## wfx

[`films/well-well-well/film/wfx.py`](films/well-well-well/film/wfx.py) (in 1 films)

Water, dust, flying bags and chips.

- `coll(name, meshes)`
- `swarm(name, c, fr, rec, rot, sc, spin)`: rec[f] = n points; every point carries one thing out of the collection
- `fly(fr, n, emit, t0, t1, seed=1, g=-9.8, drag=0.4, spread=0.6, floor=None, fps=24, jit=0.05, hold=0.5, loop=False)`: emit(born)->(origin, velocity). Returns the points per picture
- `ball(r, m, sub=2)`
- `water_mat()`
- `drop_mat()`
- `column(fr, H, rad=0.34, fps=24, at=(0, 0, 0.72))`: a solid roaring jet; H(t) = height in metres
- `spray(fr, n, H, t0, t1, seed=3, size=0.03, out=1.7, fps=24)`: drops thrown off the top of the jet, raining back down
- `crumbs(fr, n, emit, t0, t1, seed=5, size=0.012, g=-5.0, drag=1.8, spread=0.35)`: orange dust
- `puff_mat()`
- `clouds(fr, puffs, fps=24)`: puffs: (origin, velocity, born, size, life)
- `bags(fr, L, fps=24)`: L: list of path functions t -> (Matrix or None)
- `toss(o, v, b, rot, spin, g=-9.8, drag=0.5, floor=0.06, lie=None)`: flight of one bag from o with velocity v at time b; it stays where it lands

## wgear

[`films/dry-clean-only/film/wgear.py`](films/dry-clean-only/film/wgear.py) (in 1 films)

Polished leather shoes, from gear.py of well-well-well (the two names wpig.py needs)

- `nice(col)`: polished leather, white socks

## wpig

[`films/dry-clean-only/film/wpig.py`](films/dry-clean-only/film/wpig.py) (in 2 films)

The pig man in his bathing trunks: shower cap, four red shoes, a curly tail, and a behind that wobbles, dents and stretches. Plus his extra legs, the clown and their props.

- `trunks(m, z0, z1, slope, yc)`: pink trunks with white dots, painted between two heights of the resting body
- `wetten(m, k=1.0)`
- `keyset(ob, name, co)`
- `rest(ob)`
- `tail(h, b, m0)`: b = where it grows
- `cap(h)`
- `limits(h)`
- `big(s_)`: a proper ham: wide hips, two big round cheeks, thick thighs and a belly
- `pig(light=False, wet=0, hat=True)`
- `legs(wet=0)`
- `bag_art()`
- `bag_mesh(opened=True)`
- `chip_mat()`
- `chip(seed=0, size=0.075)`
- `into(L, name)`: one empty that carries the pieces
- `plunger()`
- `shovel()`: handle up +Z, blade below, its flat back towards -Y
- `torch()`

## writeup

[`films/not-beans/film/writeup.py`](films/not-beans/film/writeup.py) (in 1 films)

writeup.py : prints the shot table for README.md and the shot by shot part of SCRIPT.md, from shots.py


## wset

[`films/well-well-well/film/wset.py`](films/well-well-well/film/wset.py) (in 1 films)

The dry meadow: a bathtub, a pipe, a standpipe with a gauge, and the well. Everything lies along X. And the inside of the well.

- `gh(x, y)`
- `meadow(cx=0, back=True, front=True, dense=1.0, seed=3, clear=(), fence=9.5)`: cx: where the camera works; only what it can see is planted
- `pipe()`
- `standpipe(m, br)`: origin at its foot; returns the empty that shakes
- `tub()`
- `stones(r0, r1, z0, z1, m, seed=1, rows=None, a0=0, a1=360, inner=False, parent=None)`: a round wall of rough blocks
- `well(cap=True, deep=True)`
- `shaft(z0, z1, back=True, dark=0.55)`: inside: only the half behind him, so that the camera has room

## zebra

[`films/not-beans/film/zebra.py`](films/not-beans/film/zebra.py) (in 4 films)

The zebra: a man-shaped zebra dressed as an over-the-top 1980s big shot. Giant fluffy purple striped coat, cane with a diamond gorilla head, giant glitzed aviators, gold helmet with a plume, chain with a medallion. zebra() -> person; cane() -> object, origin where the hand holds it Face keys: aa ee oo mm ff smile frown shock blink lid perk flat slip eyes_left eyes_right eyes_up eyes_down

- `gemmat(n='Diamond', c=(0.93, 0.96, 1.0))`
- `gems(P, N, size, m, name='gems')`: many cut stones in one mesh, each sitting on P and facing N
- `furmat(name, rough=0.75)`
- `setcol(o, c)`
- `tufts(h, name, P, N, L, W, col, m, wd=0.003, droop=0.45, messy=0.28, seed=1, lift=0.8)`: fur: one bent blade of hair per point
- `sample(v, f, n, r, keep=None)`
- `head(h)`
- `shades(h)`
- `helmet(h, q, f, nr)`: a gold helmet, stones round the brim, a tall striped plume, ears through the sides
- `coat_field()`
- `coat(h)`
- `bling(h)`: the chain, the medallion and the rings
- `hands(h)`: striped hide on the hands
- `zebra()`
- `gorilla_field()`
- `cane(size=1.0)`: held just under the gorilla; the shaft goes down along -Z for .92 m; the gorilla looks to -Y

## zhead

[`films/not-beans/film/zhead.py`](films/not-beans/film/zhead.py) (in 4 films)

zhead.py: turns the Poly Haven horse bust (CC0) into the zebra's head once: even on both sides, a mouth that opens, stripes, and stores it in zhead.npz

- `ev(o)`
- `build()`
