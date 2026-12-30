# Code index

Every reusable module, taken from the newest film that has it. Older films keep their own copy, so a film always renders with the code it was made with. When you start a new film, copy from the film named here. Shot lists, renderers and mixers are per film and not listed.

Made by reading the code; signatures are exact. `python models/tools/code_index.py` rebuilds it.

## actor

[`films/in-flight-meal/film/actor.py`](films/in-flight-meal/film/actor.py) (in 46 films)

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

[`films/how-do-i-look/film/animals.py`](films/how-do-i-look/film/animals.py) (in 8 films)

Animals as single meshes with painted colours, facing -Y, standing on the floor. animal(name) -> object

- `build(n)`
- `animal(n)`
- `coat(n)`
- `seal(L=1.55)`
- `soldier(n, hat=True)`: an animal still wearing its helmet, with shape keys: turn (head to its left), nod (head up)

## bank

[`films/farty-boys-promo/film/bank.py`](films/farty-boys-promo/film/bank.py) (in 29 films)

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

[`films/how-do-i-look/film/bar.py`](films/how-do-i-look/film/bar.py) (in 2 films)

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

[`films/in-flight-meal/film/base.py`](films/in-flight-meal/film/base.py) (in 40 films)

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

## bike

[`films/farty-boys-promo/film/bike.py`](films/farty-boys-promo/film/bike.py) (in 26 films)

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
- class `Whale(size=1.0, wet=True)`, methods prof, swim, cups: 22 m of humpback, nose at y=-11. It keeps the napkin, the sleep mask and the little red hat.

## blaze

[`films/mood-lighting/film/blaze.py`](films/mood-lighting/film/blaze.py) (in 2 films)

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

## cast

[`films/in-flight-meal/film/cast.py`](films/in-flight-meal/film/cast.py) (in 48 films)

The gamer and the kicker. MakeHuman CC0 data, faces that can talk.

- class `Talker()`
- `eyes(h)`
- `finish(s)`
- `gamer()`
- `under_collar(s)`
- `kicker()`
- `face(h, a, fr, vo, who, gain=1.15, fps=24)`

## cast2

[`films/in-flight-meal/film/cast2.py`](films/in-flight-meal/film/cast2.py) (in 13 films)

The mark: a cheerful tourist. And a stand-in for the detective until the real one is in the building.

- `mark()`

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

[`films/business-meh/film/cat.py`](films/business-meh/film/cat.py) (in 1 films)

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

[`films/in-flight-meal/film/character.py`](films/in-flight-meal/film/character.py) (in 52 films)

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

[`films/farty-boys-promo/film/court.py`](films/farty-boys-promo/film/court.py) (in 20 films)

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

## crew

[`films/mood-lighting/film/crew.py`](films/mood-lighting/film/crew.py) (in 3 films)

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

[`films/in-flight-meal/film/crowd.py`](films/in-flight-meal/film/crowd.py) (in 39 films)

The other four: Dot behind the counter, Nelson and his whites, Kaylee, and the granny with the rye bread.

- `finish(h)`
- `specs(h, m, r=0.021, w=0.0016, sq=1.0)`
- `tint(h, col, part='body')`
- `dot()`
- `nelson()`
- `kaylee()`
- `granny()`

## cust

[`films/in-flight-meal/film/cust.py`](films/in-flight-meal/film/cust.py) (in 7 films)

The hungry. b the businessman, f the foodie, t the trucker, n Nana.

- `napkin(h, g)`: a white napkin tucked into the collar
- `business()`
- `trucker()`
- `trucker_cap(h, a=(0.05, 0.16, 0.07), b=(0.72, 0.7, 0.62))`: foam front, mesh back, bill
- `tache(h, col=(0.1, 0.045, 0.02))`
- `trucker()`
- `phone()`
- `tan(k)`: hold bright skin back under the daylight from the windows

## cyclops

[`films/how-do-i-look/film/cyclops.py`](films/how-do-i-look/film/cyclops.py) (in 36 films)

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
- `cyclops(dress=None, puff=None, shoes=False)`
- `corner(h)`
- `mouth_y(h, z)`
- `sandals(h)`: flip-flops: it is laundry day
- `lid_weights(kind, a)`

## deli

[`films/how-do-i-look/film/deli.py`](films/how-do-i-look/film/deli.py) (in 27 films)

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

[`films/mood-lighting/film/den.py`](films/mood-lighting/film/den.py) (in 10 films)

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

[`films/lunch-ends-at-two/film/diner.py`](films/lunch-ends-at-two/film/diner.py) (in 5 films)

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

## eaten

[`films/nugget/film/eaten.py`](films/nugget/film/eaten.py) (in 1 films)

Customers' hands that pick nuggets up, and the chosen nugget: dipped head first, bitten, still talking.

- `pinch(p, d, n, grip=30, **k)`: hand target whose fingertips meet at p. d: along the fingers, n: the way the palm faces
- `frame(p, up, front)`: matrix of the chosen one: p the bottom of the body, up along it, front the way the face looks
- `cap(n, lo=0.0392)`: a coat of honey mustard over the top of the head, with drips; r grows a little outside the crust
- `bite(n, objs, at=(0.013, -0.004, 0.0665), r=0.0275)`: a cutter that takes the top off, with tooth marks; returns it so that it can be moved in
- `crumbs(p, t0, frames, T, key, n=16)`

## eel

[`films/how-do-i-look/film/eel.py`](films/how-do-i-look/film/eel.py) (in 32 films)

The Moray Eel, businessman: a pinstripe suit, and out of its collar the neck and head of a laced moray.

- `smin(a, b, k)`
- `ell(X, Y, Z, c, r)`
- `cone(X, Y, Z, a, b, ra, rb, sx=1.0)`
- `build()`
- `skin()`
- `eel()`
- `briefcase()`: handle at the origin, hanging down -Z, long along Y

## ew

[`films/how-do-i-look/film/ew.py`](films/how-do-i-look/film/ew.py) (in 12 films)

Eye Witness: a nervous man in a suit and a bow tie whose whole head is one eye. h=witness() -> a Folk (faces -Y, feet at h.ground). Shape keys on the lids: blinkA (half shut) then blink (shut), one after the other so the lid stays round; shock, frown, worry, aa ee oo mm (the lids do the talking). h.gaze(frames,T,fn): fn(t) -> (right, up) in degrees, where the pupil points; h.pupil(frames,T,fn): fn(t) -> size, 1 is normal.

- `eye_mat()`
- `witness(dress=None, puff=None)`

## extra

[`films/the-bowl/bowl/extra.py`](films/the-bowl/bowl/extra.py) (in 4 films)

New for part 2: the tatami, the manhole man as a very long rug, the soy dish, and a giant Cheeto dressed as a clown.

- `imgmat(name, path, rough=0.9, scale=300, bump=0.5)`
- `grid(name, nx, ny, V, m, th)`
- `tatami_png()`
- class `Tatami(a=ML)`, methods at
- `roll_mesh()`: the mat rolled up, 0.92 m long, along Y, centred
- `runner_png(open_)`
- class `Runner(path, mouth, fr, fps)`, methods at
- `dish()`
- `giant()`: a Cheeto as tall as a clown, in the clown's wig, nose, eyes and ruff; stands on the origin, faces -Y

## extras

[`films/business-meh/film/extras.py`](films/business-meh/film/extras.py) (in 2 films)

Mop, clipboard, loose fries.

- `mop()`: origin on the floor in the middle of the head, handle up +Z; the head is .34 wide along X
- `clipboard()`
- `loose(L)`

## flamesim

[`films/job-security/film/flamesim.py`](films/job-security/film/flamesim.py) (in 1 films)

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

[`films/in-flight-meal/film/folk.py`](films/in-flight-meal/film/folk.py) (in 44 films)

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

[`films/in-flight-meal/film/food.py`](films/in-flight-meal/film/food.py) (in 33 films)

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

[`films/business-meh/film/frogs.py`](films/business-meh/film/frogs.py) (in 9 films)

The Yakuza Frogs: suits, wide wet heads that talk, croaking throats, gold eyes that blink one at a time. frog('boss'|'deal'|'big'|'small')

- `mline(y)`
- `build()`
- `skin(kind)`
- `eye_mat(kind)`
- `ball(r, half=False, n=36, k=22)`
- `frog(kind)`

## fx

[`films/first-national-bank/film/fx.py`](films/first-national-bank/film/fx.py) (in 30 films)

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

[`films/i-saw-that/film/game.py`](films/i-saw-that/film/game.py) (in 25 films)

the game on the giant screen: a 2 second loop, 48 pictures


## gary

[`films/first-national-bank/film/gary.py`](films/first-national-bank/film/gary.py) (in 4 films)

Gary: a vending machine with eyes, a flap for a mouth, a bow tie, and nothing but ducks. Faces -Y, stands on z=0.

- `T(s, at, size, m, font='ExtraBold', depth=0.0008)`
- class `Gary()`, methods pose, spin

## gear

[`films/farty-boys-promo/film/gear.py`](films/farty-boys-promo/film/gear.py) (in 39 films)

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

## goods

[`films/mood-lighting/film/goods.py`](films/mood-lighting/film/goods.py) (in 9 films)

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

[`films/farty-boys-promo/film/gown.py`](films/farty-boys-promo/film/gown.py) (in 20 films)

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

[`films/how-do-i-look/film/hear.py`](films/how-do-i-look/film/hear.py) (in 4 films)

hear.py [MIX.wav] : two speech recognisers listen to every line: alone, in the mix, and in the mix as a phone in a noisy room plays it

- `engines()`
- `load(p)`
- `hear(r, a, pad=0.4)`
- `norm(s)`
- `phone(a, snr=14)`: a small speaker, across a room with some noise

## hearmix

[`films/in-flight-meal/film/hearmix.py`](films/in-flight-meal/film/hearmix.py) (in 1 films)

recognise every line inside the finished mix


## home

[`films/farty-boys-promo/film/home.py`](films/farty-boys-promo/film/home.py) (in 15 films)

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

[`films/business-is-good/film/house.py`](films/business-is-good/film/house.py) (in 2 films)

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

[`films/mood-lighting/film/join.py`](films/mood-lighting/film/join.py) (in 1 films)

join.py : the pictures of the final cut: cut, punch in, shake, flash, title, end card -> out/seq2

- `frame(job)`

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

[`films/farty-boys-promo/film/kitset.py`](films/farty-boys-promo/film/kitset.py) (in 36 films)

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

[`films/first-national-bank/film/laundro.py`](films/first-national-bank/film/laundro.py) (in 25 films)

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

[`films/first-national-bank/film/law.py`](films/first-national-bank/film/law.py) (in 4 films)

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


## lips

[`films/in-flight-meal/film/lips.py`](films/in-flight-meal/film/lips.py) (in 48 films)

Lip movement from a voice recording and its words: loudness decides how far, the letters decide the shape.

- `wav(n)`
- `track(n, dt=1 / 120)`
- `mouth(vo, t, who)`: vo: [(line,start)] ; returns viseme weights at shot time t for speaker 'c' or 'm' and loudness

## loot

[`films/business-is-good/film/loot.py`](films/business-is-good/film/loot.py) (in 3 films)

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

## lrset

[`films/lunch-run/film/lrset.py`](films/lunch-run/film/lrset.py) (in 1 films)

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

[`films/business-is-good/film/man.py`](films/business-is-good/film/man.py) (in 1 films)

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

[`films/market-price/film/market.py`](films/market-price/film/market.py) (in 1 films)

What Market Price adds to Root Cause: a street in flames, the price of spaghetti, a man with noodles in his coat, the chart, the dial, the biggest BANG there ever was, letters.

- `flamemat(name, lo, hi, k, soft)`: a tongue of flame: yellow low down, red at the tip, thin at the edges, torn by noise that climbs
- class `Fire(L, watts=60)`, methods tick: tongues of flame at (x,y,z,size), each with its own light
- `nightred()`
- `dawn()`
- `page(name, W, H, draw, paper=(240, 234, 216))`
- `onplane(m, w, h)`
- `price(k)`: the menu board outside the oyster bar. k: night or dawn
- `aboard(at, yaw, k='night', s=1.0)`
- `chart(at, yaw=0, w=1.5)`
- `form2(at, rz)`
- `letterpage()`
- `dealer()`
- class `Coat(a, op, fr, T)`, methods tick: he opens it. The lining is where he keeps the spaghetti
- `mic(at)`
- `dial(shot, W, fr, T, TICK, key, hide)`: how loud do you want it
- class `Shock(p, t0, v=9.0, n=3)`, methods tick: a ring of BANG, on the street: from p, at t0
- class `Rain(bx, z, t0, n=220, floor=0.0, k=1.0, v=3.4, big=1.0, m=None)`, methods tick: it rains spaghetti. box (x0,x1,y0,y1), from height z
- `slurp(A, k, TICK)`: one noodle, four thousand dollars, gone
- `cityextra(k, TICK)`: ring of BANG over the skyline; fires go out as it passes; then the weather changes
- `extras(shot, A, fr, T, TICK, key, hide, THING)`

## mel

[`films/farty-boys-promo/film/mel.py`](films/farty-boys-promo/film/mel.py) (in 15 films)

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

## mocap

[`films/in-flight-meal/film/mocap.py`](films/in-flight-meal/film/mocap.py) (in 46 films)

Real motion capture (CMU library, BVH) for the project's MakeHuman/Mixamo rig. Clip(path) reads a file. World axes: Z up, metres, the T-pose faces -Y (like the rig). Clip.sample(t) -> (hips position, {joint: 3x3 world rotation relative to the T-pose}).

- class `Clip(path)`, methods sample
- `clip(name)`

## moth

[`films/how-do-i-look/film/moth.py`](films/how-do-i-look/film/moth.py) (in 21 films)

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

[`films/in-flight-meal/film/motion.py`](films/in-flight-meal/film/motion.py) (in 52 films)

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

## nana

[`films/in-flight-meal/film/nana.py`](films/in-flight-meal/film/nana.py) (in 14 films)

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

[`films/farty-boys-promo/film/noir.py`](films/farty-boys-promo/film/noir.py) (in 18 films)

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

[`films/farty-boys-promo/film/noise.py`](films/farty-boys-promo/film/noise.py) (in 13 films)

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
- `book(L=None)`: his book. It is a book
- `cricket(at)`
- `loading(g, fr, T, key, M, k)`: k=dict(t0 first bullet, step, shut). M(t) is the gun; g the cylinder
- `palmful(A, fr, T, key)`: lint, a button, one noodle
- `library()`
- `cruiser()`: front towards -Y
- `police(fr, at=(-3.0, -5.2), yaw=78, watts=1.0)`
- `beat(t, f=6.1, p=0.0)`
- class `Band(amp, fr, T, sign='LOUD', head='ME')`, methods tick: amp(t): 0 silent and still .. 1 as loud as it goes
- `glow(fr, T, amp)`: what the show throws on the faces of people who look at it
- `extras(shot, A, fr, T, TICK, key, hide, THING)`

## noodle

[`films/business-meh/film/noodle.py`](films/business-meh/film/noodle.py) (in 9 films)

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

[`films/lunch-ends-at-two/film/noon.py`](films/lunch-ends-at-two/film/noon.py) (in 1 films)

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

[`films/business-meh/film/office.py`](films/business-meh/film/office.py) (in 1 films)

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

[`films/in-flight-meal/film/oldcast.py`](films/in-flight-meal/film/oldcast.py) (in 39 films)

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

[`films/farty-boys-promo/film/opinion.py`](films/farty-boys-promo/film/opinion.py) (in 14 films)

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

[`films/business-meh/film/pancakeman.py`](films/business-meh/film/pancakeman.py) (in 4 films)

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

[`films/first-national-bank/film/pasta.py`](films/first-national-bank/film/pasta.py) (in 8 films)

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

[`films/finger-food/film/paws.py`](films/finger-food/film/paws.py) (in 1 films)

Spaghetti Hands: a concert pianist in tails whose hands are spaghetti. man(hands=False) -> Folk, cut off at the cuffs (hands=True keeps his real ones). Paw(actor,'Left',...) : one spaghetti hand. Five limp fingers of noodles hang from the cuff and are simulated; pose(t) can take over and make a hand of any size out of them. Call .tick(t).

- `man(hands=False, only=False)`: only: nothing but two bare forearms, to stick out of a pile
- `cuffs(h, hands)`
- `eveningwear(s, name, meta)`
- `tails(h)`: the two long tails of a tailcoat
- class `Skin(n, k, rad, sides, sauce, name)`, methods set
- `frames(X)`: frames that do not twist along curves X (g,k,3) -> T,A,B
- `core_mat()`
- class `Paw(a, S, L=0.46, R=0.0165, m=17, rad=0.0046, floor=0.0, pose=None, w=None, rr=None, solids=(), t1=6.0, seed=1, meat=True, grow=None, hide=None, balls=True, wind=0.0, nr=None, jolt=None)`, methods base, roots, sim, guide, noodles, tick: L finger length, R finger radius, m noodles a finger. pose(t)->(5,K,3) with weight w(t). solids: [(lo,hi)] boxes the noodles lie on. grow(t) scales radius and length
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

[`films/in-flight-meal/film/people.py`](films/in-flight-meal/film/people.py) (in 49 films)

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

[`films/first-national-bank/film/pizza.py`](films/first-national-bank/film/pizza.py) (in 7 films)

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

## place

[`films/a-regular-day/film/place.py`](films/a-regular-day/film/place.py) (in 1 films)

The koi garden with its house, the country road, and the market street.

- `nz(x, y, s=0)`
- `pond_r(a)`
- `pond_d(x, y)`: <1 inside the pond
- `shore(a, k=1.0)`
- `height(x, y)`
- `ground(m, n=150, size=60)`
- `ground_mat()`
- `water(z=-0.14, size=(7.6, 5.4), tint=(0.55, 0.72, 0.62), ripple=None, wave=1.0, fps=24, fr=())`: clear water: sees through when looked down on, mirrors at a glance. ripple=[(x,y,t0)]
- `fog(at, w, h, a=0.5, col=(0.86, 0.88, 0.9), seed=0, turn=0, drift=(0.1, 0.02), scale=0.35, flat=False, power=1.0, fps=24, soft=0.35, emit=1.0, base=0)`: a soft drifting sheet of mist, upright (or lying flat)
- `flora(names)`: heavy plants are kept in one .blend and appended by name
- `bamboo_kinds(k=3)`
- `inst(objs, pts, name='i')`
- `rock(at, turn=0, s=0.4, i=0, sz=None, tilt=(0, 0))`
- `toro(at, s=1.0, turn=0, lit=0)`: stone lantern
- `bridge(at, turn=0, L=4.2, w=1.15, h=0.62)`
- `paving(pts, m, r=0.34, seed=0, z=0.0)`: irregular flat stepping stones
- `tiled(x0, x1, ridge_y, ridge_z, eave_y, eave_z, m, pitch=0.27, course=0.24, parent=None)`: one curved slope of round grey tiles, from ridge to eave
- `roof(x0, x1, y0, y1, ze, zr, m, wood, over=0.9, gable=0.5, parent=None)`
- `shoji(x0, x1, y, z0, z1, wood, paper, nx=3, nz_=5, parent=None)`
- `house_mats()`
- `house(open_=True)`
- `room(M)`: what stands inside: bedding, screen, scroll, tea, lamp
- `quilt(m, y0, y1, z, puff=0.0, fold=0.0)`: bed cover draped over the sleeper
- `garden(view='wide', mist=1.0, inside=False, fps=24, ripple=None, koi=True, plants=True, fr=(1,), pondfog=10)`
- `pathfree(x, y)`
- `clipped(R)`: cloud-pruned azaleas: a dome dressed in small leaves
- `lilies(R)`
- `fence()`: bamboo fence with a roofed gate on the west side
- `gate(M)`
- `redden()`
- `fresher()`: the scanned plants are dark and dry: lift them to a wet morning green
- `ridge(y, h, col, seed, peak=None, gap=None)`: a ring of hills round the whole set, y metres away; peak=(bearing deg from north, half width deg, height)
- `hills(warm=0.0)`
- `cloth(x0, x1, y, z0, z1, m, slits=3, parent=None, sway=0.03, seed=0)`: noren: a hanging split curtain
- `shop(at, turn, M, w=5.0, col=(0.05, 0.09, 0.22), seed=0)`: two-storey wooden shop, front along local -Y
- `stall(kind, M, FPS=24)`
- `road_ground(folder='park_dirt', size=2.4, tint=(0.95, 0.82, 0.68))`
- `street(mist=1.0, merch=True, fps=24)`
- `road(mist=1.0, length=60)`: country track between wet rice fields; the ox walks north along x=0
- `room_light(e=70)`: light through the open doors, plus a low warm lamp, so the room reads

## places

[`films/mood-lighting/film/places.py`](films/mood-lighting/film/places.py) (in 9 films)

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

## props

[`films/in-flight-meal/film/props.py`](films/in-flight-meal/film/props.py) (in 44 films)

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

## rat

[`films/mood-lighting/film/rat.py`](films/mood-lighting/film/rat.py) (in 1 films)

Fat Rat: a man with a rat's face, more or less. Built like the pig man (folk.py): a soft muzzle pushed out of the human face, round ears, whiskers, two long teeth, a bare tail. A huge belly on thin legs, a head that is too big and one eye that is bigger than the other. He wears a velvet smoking jacket. rat() -> person

- `sculpt(s)`
- `skin(h)`: thin grey-brown hide; pink where the hair stops: muzzle, ears, hands, tail
- `ear(sx, m, sk)`: round, thin and far too large, like a satellite dish
- `bright(o, k=0.55)`: small eyes under a heavy brow go black in shade: they glow a little, so they always read
- `rat(light=False)`

## record

[`films/how-do-i-look/film/record.py`](films/how-do-i-look/film/record.py) (in 3 films)

Records Madame Hem (Kokoro, new voice) and, until the ElevenLabs file is here, a stand-in for Eye Witness. Writes vo/*.mp3 and words.json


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

[`films/first-national-bank/film/resto.py`](films/first-national-bank/film/resto.py) (in 4 films)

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

[`films/farty-boys-promo/film/rider.py`](films/farty-boys-promo/film/rider.py) (in 26 films)

Seats, stands and pedals a person. pose(t) returns, in the space of a moving frame M (front = -Y, floor = z 0): M, hips, pelvis=(forward, yaw, roll) degrees, spine (total bend), feet {side: (ball of foot, heel-up degrees, toe-out)}, knee (outward spread), head (yaw, nod, roll), hands (world targets as in actor.py), look (world point, weight), grow

- class `Rider(person, pose, fps=24)`, methods world, ankle, solve, bake
- `grip_bar(M, i, side, **k)`: hand on the tandem's handlebar i (0 front, 1 rear); M = bike matrix
- `seat_pose(M, i, ang, person, lean=14, hands=(1, 1), bounce=0.0, feet=True, **k)`: riding position on saddle i

## room

[`films/lunch-ends-at-two/film/room.py`](films/lunch-ends-at-two/film/room.py) (in 1 films)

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

[`films/business-is-good/film/rooms.py`](films/business-is-good/film/rooms.py) (in 3 films)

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

[`films/first-national-bank/film/rugs.py`](films/first-national-bank/film/rugs.py) (in 5 films)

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

[`films/business-meh/film/scam.py`](films/business-meh/film/scam.py) (in 8 films)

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
- `S24(X)`
- `S25(X)`
- `whale(X, path, jaw=None, lid=lambda t: 0.0, up=lambda t: 0.28 * sin(2 * pi * 0.55 * t), side=lambda t: 0.0, on=lambda t: True, sc=1.0, fin=None)`
- `S26(X)`
- `pole(X, frm, tip, L, sc=1.0, kind='salmon', size=20.0, on=lambda t: True)`: one long chopstick, a string and the bait. frm(t), tip(t): its ends; L(t): length of string; returns where the salmon hangs
- `rider(X, WM, w, look, aim, tipL=4.6, soot=0.55, **k)`: he stands on its nose, holding the chopstick with both hands. WM(t): the whale's matrix; aim(t): where the tip points, in the whale's space
- `S27(X)`: table service: he stands on its nose and turns to the big eye beside him
- `S27B(X)`
- `towers(X, items)`: tall neighbours, close to the camera, with proper windows
- `S28(X)`
- `S29(X)`
- `S29B(X)`: beside him, at the speed of the whale. The town goes by underneath
- `S30(X)`
- `S31(X)`
- `rings(X)`
- `S32(X)`
- `spout(X, at, t0, n=70, h=4.2)`
- `S33(X)`
- `S34(X)`
- `S35(X)`: one of the three has not been awake until now

## score_lib

[`films/mood-lighting/film/score_lib.py`](films/mood-lighting/film/score_lib.py) (in 1 films)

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

## score_tail

[`films/mood-lighting/film/score_tail.py`](films/mood-lighting/film/score_tail.py) (in 1 films)

- `room(x, d=0.4, w=0.12)`
- `limit(x, c)`
- `lufs(p)`

## script

[`films/lunch-ends-at-two/film/script.py`](films/lunch-ends-at-two/film/script.py) (in 1 films)

script.py OUT.md : the script, written out from the shot list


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

[`films/in-flight-meal/film/setpieces.py`](films/in-flight-meal/film/setpieces.py) (in 49 films)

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

[`films/how-do-i-look/film/setroom.py`](films/how-do-i-look/film/setroom.py) (in 13 films)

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

[`films/well-well-well/film/sets.py`](films/well-well-well/film/sets.py) (in 5 films)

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

[`films/mood-lighting/film/sets2.py`](films/mood-lighting/film/sets2.py) (in 1 films)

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

[`films/how-do-i-look/film/shop.py`](films/how-do-i-look/film/shop.py) (in 1 films)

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

## shout

[`films/first-national-bank/film/shout.py`](films/first-national-bank/film/shout.py) (in 5 films)

shout.py ASSETS : Tony's lines as a man who sells pizza by shouting. Kokoro says them (free, on this computer), then the voice is pushed: higher and wider melody, a bright pressed tone, long vowels, a little overload.

- `push(v, lift, wide, hold)`: lift in semitones; wide: how much bigger the melody gets; hold=[(from,to,times longer)] in parts of the sentence

## shrimp

[`films/how-do-i-look/film/shrimp.py`](films/how-do-i-look/film/shrimp.py) (in 28 films)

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

[`films/business-meh/film/shrimpy.py`](films/business-meh/film/shrimpy.py) (in 9 films)

Where this film meets part 1's detective: his arms, the revolver, and what its bullets do.

- `shrimp(shot)`
- `weight(d, t)`
- `kick(bangs, t)`
- `arms(shot, d, kw, X)`: left hand as the shot says; right hand hangs with the gun, or points it
- class `Gun(shot, a, bangs)`, methods m, muzzle, bake
- `size(w)`
- `crown(w, at, top, A, t1, fr, T, key)`: what lands on top of the pile
- `spaghetti(shot, A, ST, fr, T, TICK, mode, key, hide)`

## slime

[`films/lunch-ends-at-two/film/slime.py`](films/lunch-ends-at-two/film/slime.py) (in 2 films)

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

[`films/how-do-i-look/film/snail.py`](films/how-do-i-look/film/snail.py) (in 6 films)

The snail burglar: striped jersey, eye mask on his stalks, and somebody else's property where his shell should be. s=Snail(spec); s.bake(frames,T,vo) local axes: the head points to -Y, the floor is z=0; about 1.9 m long, eyes 1.12 m up

- `field()`
- `skin()`
- `path_s(P)`: how far along the jersey a point is, from the hump to the chin
- `ball(r, n=30, k=18, half=False)`
- class `Snail(d)`, methods stick, extras, pos, world, pose, mouth, eyes, bake
- `slime(sn, length, T, fr)`: the wet track behind him

## song

[`films/farty-boys/film/song.py`](films/farty-boys/film/song.py) (in 1 films)

song.py KOKORO_FOLDER : the Farty Boys song, sung by Kokoro voices. Each syllable is spoken once, then put on its note and its beat with WORLD. Writes vo/{n,k,j}_song.mp3 (one track per singer, as long as the song, for the lips), out/{gang,...}.npy for the mix, and the syllable times into words.json. The words are Ken's. The melody, the chords and the beat are drafts.

- `third(m)`: the note two steps up in C major

## spag

[`films/farty-boys-promo/film/spag.py`](films/farty-boys-promo/film/spag.py) (in 27 films)

Shot things turn to spaghetti. Spag(objects or points, at, t0) : the victim stands for a moment as itself, made of noodles, then slumps into a pile with sauce and meatballs. Call .tick(t) before every picture. .top(t) is the height of the pile, so a hat can land on it.

- `pasta()`
- `surface(objs, n=26000, seed=1)`: points spread over the skins of objects as they are now (world space)
- `heap(n, k, R, H, rg, step)`: n noodles lying in a mound: loops that follow its surface
- class `Spag(src, at, t0, R=0.52, H=0.3, n=520, k=40, rad=0.0058, hold=0.34, floor=0.0, seed=1, sides=6, meat=5, still=False, drop=1.0, name='runner_spag')`, methods hgt, top, dome, basil, pos, skin, tick

## sprops

[`films/business-meh/film/sprops.py`](films/business-meh/film/sprops.py) (in 9 films)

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

[`films/business-meh/film/stack.py`](films/business-meh/film/stack.py) (in 4 films)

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

[`films/farty-boys-promo/film/sticks.py`](films/farty-boys-promo/film/sticks.py) (in 35 films)

sticks.py out.png clip[:t0:t1] ... : stick-figure strips, 14 poses each, with times in seconds


## store

[`films/return-window/film/store.py`](films/return-window/film/store.py) (in 1 films)

MEGA MART: the returns desk, the wall of things people brought back, and the aisles behind the queue.

- `floor()`
- `shelf(x, y0, y1, face, seed, rows=4, d=0.42)`: a run of supermarket shelving along y, stocked with boxes; face +1 looks along +x
- `sign(txt, at, size, w, h, col, ink, emit=0, rz=0, th=0.05)`
- `returns()`: shelves behind Todd
- `counter()`
- `lights(on=1.0)`
- `build(near=True, far=True)`

## street

[`films/farty-boys-promo/film/street.py`](films/farty-boys-promo/film/street.py) (in 37 films)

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

[`films/how-do-i-look/film/strip.py`](films/how-do-i-look/film/strip.py) (in 3 films)


## supers

[`films/farty-boys-promo/film/supers.py`](films/farty-boys-promo/film/supers.py) (in 7 films)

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

[`films/lunch-ends-at-two/film/toppings.py`](films/lunch-ends-at-two/film/toppings.py) (in 5 films)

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

[`films/mood-lighting/film/town.py`](films/mood-lighting/film/town.py) (in 4 films)

Main Street: BAKERY, FIRE EXTINGUISHERS, ICE, FIREWORKS ... street(); engine(at,yaw); balloons, banner, cake.

- `street(opening=True)`
- `banner(s='GRAND OPENING')`: hangs under the awning
- `balloon(col, i)`
- `engine(at=(0, 0), yaw=0)`: a fire engine, 7.6 m, nose towards +X
- `cake(soggy=False)`: on a plate, z=0 under the plate; one candle

## troupe

[`films/in-flight-meal/film/troupe.py`](films/in-flight-meal/film/troupe.py) (in 33 films)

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

[`films/the-bowl/bowl/unicorn.py`](films/the-bowl/bowl/unicorn.py) (in 2 films)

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

[`films/in-flight-meal/film/uniform.py`](films/in-flight-meal/film/uniform.py) (in 25 films)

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

## veh

[`films/farty-boys-promo/film/veh.py`](films/farty-boys-promo/film/veh.py) (in 14 films)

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

## voice

[`films/lunch-ends-at-two/film/voice.py`](films/lunch-ends-at-two/film/voice.py) (in 1 films)

voice.py: the same polish for every spoken line: less mud, more consonants, even loudness

- `eq(a, sr, pts)`
- `env(a, sr, att, rel)`: a level follower, in steps of one millisecond
- `level(a)`
- `polish(a, sr, who)`

## voices

[`films/in-flight-meal/film/voices.py`](films/in-flight-meal/film/voices.py) (in 5 films)

- `main(only=None)`
- `hear()`

## wear

[`films/how-do-i-look/film/wear.py`](films/how-do-i-look/film/wear.py) (in 1 films)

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

## wpig

[`films/well-well-well/film/wpig.py`](films/well-well-well/film/wpig.py) (in 1 films)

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

[`films/business-is-good/film/zebra.py`](films/business-is-good/film/zebra.py) (in 2 films)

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

[`films/business-is-good/film/zhead.py`](films/business-is-good/film/zhead.py) (in 2 films)

zhead.py: turns the Poly Haven horse bust (CC0) into the zebra's head once: even on both sides, a mouth that opens, stripes, and stores it in zhead.npz

- `ev(o)`
- `build()`
