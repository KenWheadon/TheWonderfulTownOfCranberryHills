# Film to manga (Shrimp Detective chapters 1 and 2)
Each comic panel is a fresh camera set up inside the film's own Blender scene, turned into ink.
- `film/panels.py`, `film2/panels.py`: pages, panels, which film shot and second, camera (at, look, lens)
- `film/letters.py`, `film2/letters.py`: every bubble, caption, sound effect and drawn extra
- `film/comic.py` renders a panel (light pass + sharp geometry pass), `pack.py` packs it, `ink.py` inks it, `page.py` builds pages, `book.py` binds the PDF. film2 links to the same scripts.
Unpack to ~/w. Also needed there: chapter 1 scenes from shrimp/source/film-code.tar in film/, chapter 2 scenes from shrimp-frogs/source/film-code.tar in film2/, film-kit.tar (human, mpfb, lib), Poly Haven assets in dl/, Python 3.13 venv with bpy numpy scipy pillow opencv scikit-image OpenEXR img2pdf, fonts Comic Neue, Bangers, Dela Gothic One, Yuji Boku (all open licence) in fonts/.
Changed film files: film/film.py (R.A, R.T, R.hits), film2/film.py (R.gun, R.A).
Rough look: `SC=.4 bash film/render.sh 1a 1b; SC=.4 bash film/inkall.sh 1a 1b; SC=.4 python film/page.py 01`. Full size: same without SC. Never run more than two renders plus two inkers at once (memory).

Chapter 3 (Finger Food) is film3/: scenes from finger-food/source/film-code.tar, its voices in c3/vo/ (their names clash with chapter 2's), extra assets `python film3/getph.py m:utility_box_01 m:covered_car`. film3/ links to the shared scripts in film/ (comic, pack, exr, ink, seams, page, book, contact).

Chapter 4 (Angel Hair) is film4/: scenes from angel-hair/source/film-code.tar, its voices in c4/vo/, extra assets fetched with film4/getph.py (picture frames, painted_wooden_cabinet, dining_chair_02, ceramic_vase_01, brass_candleholders). Its ink rules are the BOOK=='4' lines in film/ink.py. A panel can hide objects with P[id]['hide'], for example Shrimp's tail.

Chapter 5 (Served Cold, draft 3, see its own section below) is film5/: scenes from served-cold/source/film-code.tar, its voices in c5/vo/. It has a second spot colour, blue (24,98,222), only for Melikoi, his name on the card and his eye beams (the BOOK=='5' lines in film/ink.py). `pl` on a panel raises the threshold for noodle lines, for dense far-off noodles.

## Chapter 6, Second Opinion
Scenes come from `second-opinion/source/film-code.tar`; copy its `film/` to `film6/`, link the shared scripts, and add `R.A=A; R.T=T; R.hits=[]` before `R.go=tick` in `film6/film.py`. 33 pages, 74 panels. The ink rules are under `BOOK=='6'` in `ink.py`: blackboard white on black, pale metal tools on page 9, Salandra's dress, the cart, rocket fins, parachute and umbrella in red. Blue stays reserved for Melikoi (chapter 5).

## Print edition (7 x 10 in, Amazon KDP)
`film/trim.py` holds the book's size, margins and the page each chapter starts on. A chapter whose `panels.py` says `PRINT=True` (chapters 1 and 2 so far) is laid out for it: 300 dpi, bleed, a wider spine margin, book page numbers, lines of at least .75 pt, and lettering that is moved in from the cut by itself.

    bash film/render.sh PANELS..; bash film/inkall.sh PANELS..; python film/page.py
    python film/printbook.py al-dente-print.pdf "Shrimp Detective 1: Al Dente" 5 ~/w/pages
    python film/preflight.py al-dente-print.pdf 5 ~/w/pages

New dialogue only needs `letters.py` changed and the last three steps from `page.py` on; no rendering. `bonus.py` makes the "Bonus page waiting" stand-in, which `printbook.py` adds after a chapter with an odd number of pages (render and ink the panel `bonus` first). `book.py` still makes the screen edition of the other chapters.

## The new look, chapters 1 and 2
Both chapters were redrawn in it: 27 and 30 pages. The first versions are in the git history. `DRAFT2=True` in `panels.py` turns on the new noodles in the shared scripts, and `SPAN` in `trim.py` holds each chapter's number of pages.

- **Turning into spaghetti** is told in beats: the shot, half person and half noodles, the collapse with what they wore left hanging in the air, meatballs falling, the landing.
- `melt.py` makes the half-way moment. `half(who, cut, hit, away)` in `panels.py` turns everything below `cut` into combed noodles that burst out along `away`. `hang`, `fall` and `lift` do the other beats.
- `spag.py` here replaces the film's: fewer, thicker noodles and bigger meatballs. Every eighth noodle is its own object, so the inker can put a line between any two that touch.
- `ground='black'`, `'red'` or `'white'` puts the figure on flat colour with speed lines. `nofg=('s',)` leaves somebody out. `roll` tilts the camera.
- `('trail', ...)` in `letters.py` draws the speed lines and pale rings behind something that falls; `('ticks', ...)` the strokes round a landing.
- Chapter 2 has poses of its own for the sword (`swing` and `lift` in `film2/film.py`), and `blade` in `film2/panels.py` makes it larger. `slash` in `film2/letters.py` cuts a panel in two, and `past` sends cards by on both sides.
- `page(...)` takes slanted gutters: the height of each row's lower edge at the left and at the right, and the top and bottom of every upright gutter.

`python film/screenbook.py OUT.pdf TITLE ~/w/pages [BOOK]` binds the pages at their trimmed size for reading on a screen.

`python film/sheets.py ~/w/pages ../../pages/al-dente` saves the finished pages at print size for the repository. Chapter 5 needs `--blue` as well.

### Chapter 3 in the new look
36 pages, 87 panels, no `bonus.py` page needed. `film3/spag.py` is a link to the shared `film/spag.py`, like `melt.py`. `film3/film.py` gives his spaghetti hands fewer, thicker noodles and lets `melt.split()` outline each one. In `film3/panels.py`, `half()` takes a list of balls (place, radius) as well as a height, `onehand` turns only the waving hand, and `bullet()` puts the bullet and its path in the picture. `reach()` and `sauced()` stage the taste (hand, sauce on the finger, tongue). `dodge()` bends his whole body out of the way of a bullet. `limp()` is the noodle that cannot pull the trigger, `duel()` and `give()` put the revolver in Shrimp's hand, and `chest()` turns him to spaghetti from the place the bullet went in. The camera stays on the road side for that whole shot, so he is always on the right and the bullet always flies from left to right. A panel's `mk` changes the shot itself before it is built. `waveblur()` in `film3/letters.py` draws the motion blur of a waving hand. Rendering takes about an hour on 4 cores with three panels at once; with five, 16 GB of memory is not enough.

## Chapter 2, redrawn
30 pages, 94 panels, in `film2/panels.py` and `film2/letters.py`. The words differ from the film's in a few places, such as "It's just a game. You should see how it plays."

- `unravel(q)` in `film2/panels.py` turns the last `q` of the dealer's tongue into a bundle of strands, so the spaghetti can climb from the gun to his mouth.
- `CARDS` gives the boss a fan of cards instead of his sword. `AIM_D` turns Shrimp Detective towards the dealer.
- The boss counts six shots and there have been seven: one each for two frogs, one for the tongue, three for the dealer, one for the sword. Keep that count.
- The inked pictures are in [`print-art/chapter-2`](../../print-art/), so the words can change without a render.

## Chapter 4, redrawn
`film4/panels.py` and `film4/letters.py` hold the redrawn chapter, 42 pages with the cover. The first version (30 pages) is in the git history. `film4/` also needs links to `film/melt.py`, `film/spag.py` and `film/trim.py` (these replace the film's own `spag.py`).

- `film4/wife.py` draws Shrimp's wife with thick noodles wound round her: `wind` while she sits, `sag` when she lets go, `drop` for her hat and pearls in the air.
- In `half(who, cut, ...)` the cut can slant: give `(a point, the direction that is spaghetti)` instead of a height. `wings` leaves Dennis's wings in the air, `ball` is a single falling meatball.
- `barrel` in `film4/letters.py` is the view out of the gun.
- `python film/screenbook.py OUT.pdf TITLE ~/w/pages4 4` binds it.
- Pages 4, 6, 9, 12, 16 and 31 have lines that the film does not. The stare-off (15), the meatball going out of the door (17), the moth's eyes (26) and the full figure (39) are new too.
- `sweat` in `film4/letters.py` draws drops of sweat; `rollout` in `film4/panels.py` is a ball rolling along the floor.
- The inked pictures are in [`print-art/chapter-4`](../../print-art/), so the words can change without a render.

## Chapter 5, draft 3
38 pages and 96 panels, in chapter 1's draft 2 style (`PRINT=DRAFT2=True`). Set up `served-cold` with `setup_film.py`, rename its `film/` to `film5/`, lay `source/film5/` over it, and link the shared scripts from `source/film/` into it, `trim.py`, `melt.py` and `spag.py` too. The voices go in `c5/vo/`.

- Three things turn into spaghetti, each in beats: the hydrant (pages 4 and 5), the trash can (11 and 12) and Melikoi (34 and 35). `hang` and `fall` in `film5/panels.py` also move the hat.
- `inkable()` in `film5/film.py` thickens the eye beams and the noodle ball.
- `ink.py` puts a white edge round the sunglasses, or they vanish under the black hat brim.
- `screenbook.py OUT.pdf TITLE ~/w/pages5 5` keeps Melikoi's blue in the PDF.
- The fire hydrant is red (`ink.py`), and `HATON` sets his hat on it.
- The last line is "I paid forty.", after the $9.99 tag. The film still says "I know."
- The inked pictures are in [`print-art/chapter-5`](../../print-art/), so the words can change without a render.

## Chapter 6, drafts 2 and 3
`film6/panels.py`, `film6/letters.py` and `film6/turns.py` hold draft 3: 46 pages, 111 panels. It is draft 2 (38 pages) with the notes from its first read. Drafts 1 and 2 are in the git history. `film6/` also needs links to `melt.py`, `spag.py`, `trim.py` and `screenbook.py` from `film/`. Panels that stayed kept their old ids, so an id no longer says which page it is on.

- `turns.cu(who, az, el, dist, lens)` puts the camera round a face, a hand (`('b','Right')`) or a thing (`'@bowl'`), so a close-up needs no coordinates.
- `turns.tidy` runs on every panel and refills Salandra's bowl with combed noodles (`nest`), some over the rim. The film's own pile inks as crumpled paper.
- `turns.rise` is the way back from spaghetti: somebody whole above a cut, noodles from there down into the bowl.
- On a flat ground, take away what stands in front (`set=dict(cart=0)`), or it cuts holes in the noodles.
- `fgr=('bowl','hotdog')` in a panel keeps things made of parts on a flat ground. `set` may be a function, for a person the film shot does not have.
- Panels on the street take about three minutes each at full size, the others about one.
- Show the work: ask for a tool, hand it over, use it, one panel each (`atwork`, `vend`). `T.aim` puts a tool in a fist so that its end touches a place, `T.lift`, `T.toss` and `T.twirl` make the noodles follow it, `T.squirt` and `T.shreds` pour.
- `T.welling`, `T.tear` and `T.splash` are the tear, `T.moon` is the moon behind somebody's head.
- Two full pages on the street at full size need about 3 GB each. Four at once can run out of memory on 16 GB; run two or three.
- The inked pictures are in [`print-art/chapter-6`](../../print-art/), so the words can change without a render.

## Chapter 7, Noise Complaint
`film7/panels.py` and `film7/letters.py`: 44 pages, 103 panels, all from the film's own scenes. Set up `noise-complaint` with `setup_film.py --to ~/w`, rename its `film/` to `film7/` and its `vo/` to `c7/vo/`, lay `source/film7/` over it, and link the shared scripts from `film/` into it, `melt.py`, `spag.py`, `trim.py` and `screenbook.py` too.

- Shrimp Detective stands on the left and the person he complains to on the right, in every encounter. The film leaves him out of S22, S26 and S30; `shooter()` and `aim()` put him in.
- A panel with BANG! is taken a moment before the hit (`t` just under the shot's `hit`), so the person is still whole. The flash is drawn by `bangs` in `letters.py`.
- `put(name, ...)` moves what somebody wore or held (chips, glasses, beret) into the air or on to the pile. Name it in `fgr`, or it is lost on a flat ground.
- `bigcricket` enlarges the cricket twelve times before it turns, because the noodles are made for people. `rounds()` says how far each bullet still sticks out of the cylinder.
- Red is noise: the bag of chips, the loud shirt, the noisy man's shirt, drums and megaphones. The officers are solid black, so their close-ups are on white or red ground. All of this is under `BOOK=='7'` in `ink.py`.
- The light pass is smaller than in the other chapters (`lp` in `comic.py`), which halves the time.
- Ken's changes to the words: "You just did." comes from off panel in the BANG picture on page 23, and on page 24 the man says "Hi there!" before "Loud shirt." goes with the shot. The film has neither.
- Words that the film does not have: "That noise.", "Better.", "Lint. A button. One noodle.", and "There's always more in the pocket." a second time, over the empty hand. The officer says "Shrimp Detective! Thank God!"; the recording has it the other way round.
- The last page has the noisy man still playing behind him. Chapter 8 starts there.
- The inked pictures are in [`print-art/chapter-7`](../../print-art/), so the words can change without a render.

## Fresh Pasta, the bonus comic
30 pages with the cover, in `filmfp/`, made from the finished film's scenes in the style of the redrawn chapters. Set up `fresh-pasta` with `setup_film.py`, rename its `film/` to `filmfp/`, lay `source/filmfp/` over it, and link the shared scripts from `source/film/` into it (`melt.py`, `spag.py` and `trim.py` too). Put `source/film6/` beside it: the bowl uses its `nest()`. `BOOK` is `fp`, and its ink rules are the `BOOK=='fp'` lines in `ink.py`.

- **The school photo is a panel of its own.** Render and ink `ph` first and save it as `filmfp/gen/kidphoto.png` (a copy is in `source/filmfp/kidphoto.png`). `ink.py` prints it as it is on the fridge panels.
- `pasta.py` gives the boy's shirt and bow tie their own materials, so that the shirt is white and the tie red. The tripod camera's parts are called `cam_...`.
- Sides: Mom left and the boy right in the kitchen; the boy left and the photographer right in the gym, close-ups too.
- Four things turn into spaghetti, each in beats: the cereal (page 5), the camera (14 and 15), the photographer (22 and 23, from the head down, because the beams hit his face) and the photo (27).
- Lines the film does not have: "You're staring." (3 and 28), "I looked at the floor / the ceiling / the wall.", "It was a very good wall.", "So I looked at it.", "I rented two.", "The camera was fine.", "That night."
- The boy is on the last page, which he is not in the film: Mom's own rule comes back at her. `who='kid'` on role `o` makes him there.
- It has the last place in `SPAN` in `trim.py`. When chapters are added before it, run `page.py` again for the page numbers; nothing needs a render.
- The inked pictures are in [`print-art/fresh-pasta`](../../print-art/), so the words can change without a render.

## Chapter 8, Root Cause
`film8/` is laid over the film's own `film/` (`setup_film.py root-cause`), with links to the shared scripts in `film/`. 42 pages, 94 panels. Its ink rules are the `BOOK=='8'` lines in `ink.py`. Changed film files: `film.py` (`R.A`, `R.T`, `R.hits`) and `hunt.py` (thicker noodles, so they read in print).

- Red is for him, his bullets, the noisy man's things (T-shirt, drums, speaker caps, megaphones), the last word on the label, and the fire.
- `turns.tidy` runs on every panel, `turns.mow` takes away grass that stands in front, `turns.only` leaves the people and what you name, `turns.hidden` takes a person out. `turns.cu` also takes `'gun'` and `'@visage'`, the tree's face.
- Lines keep away from printed words (label, sack, book), or small type fills in.
- His tail reads as something else when it hangs straight behind or under him. Turn him, or hide it (`notail` in `panels.py`).
- The tear is drawn in `letters.py` (`tear()`), because the film's own is too small for ink.
- Three full-size renders at once need about 11 GB. Do not ink at the same time on a 16 GB machine.
- The inked pictures are in [`print-art/chapter-8`](../../print-art/), so the words can change without a render.
- Words that differ from the film: "First, I got my hat back." and "That was the easy part." (chapter 7 ends without his hat), "A minute later.", "Literally one chapter ago." with a picture of the mime from Noise Complaint. The ending is in another order: the three "Dun!"s come first, and "I was gone one night." has the last page to itself.

## Chapter 11, Joy Ride
`film11/` stands on Root Cause's film: `setup_film.py root-cause`, rename `film/` to `film11/`, lay `source/film11/` over it, and link the shared scripts from `source/film/` into it. There is no film of this chapter. 45 pages with the cover, all of them roughs so far. Its ink rules are the `BOOK=='11'` lines in `ink.py`.

- `scenes.py` has one function for each place. A panel in `panels.py` is a scene and a camera. For the two of them in a car, the camera is in the space of the car (`loc=1`); write `loc=0` to place it in the park.
- `SC=.4 bash film11/render.sh 7a 7b` draws and inks roughs. Without `SC` it is full size.
- Materials that start with `Pk` belong to the park and are printed flat. `thin` is the distance from which the rides get no outline, so that thin white bars stay white on the night.
- `page.py` keeps whole balloons inside the safe area for this chapter, not only their words.

## Chapter 13, Smoking Gun
`film13/` also stands on Root Cause's film and has no film of its own. 32 pages with the cover, all roughs so far. [Its hand-off](../film13/HANDOFF.md) has the steps. Its ink rules are the `BOOK=='13'` lines in `ink.py`.

- **People from the avatar films** (Mr. Finley, Dry Eye Eel) have another body system. `film13/avatars/` poses them in their own film and saves plain meshes that any comic can load with `town.guest()`. They can turn to spaghetti like everybody else.
- **Mr. Finley looks the same in every chapter of Volume 3** (Ken, December 31, round 2): his regular businessman outfit from the films, a dark suit with a white shirt and a striped tie, also in the go-kart. No racing suit, no tracksuit. The go-kart is grey, his head is red dots with a white belly, and he has one clear red flame with a white core. Only the fire is solid red. `bake_fin.py` saves him as the film In My Way has him; the tones are the `finmale` rules in `ink.py`.
- Materials that start with `Tn` are the street. Shop glass is one light tone, so that black suits stand out from it; only the upper windows are black.

## Chapter 10, Crime of Fashion
`film10/` stands on Noise Complaint's film and has no film of its own, only a storyboard. 41 pages with the cover, all roughs so far. [Its hand-off](../film10/HANDOFF.md) has the steps. It is inked by chapter 9's rules (`N9` in `ink.py`) and the `BOOK=='10'` lines.

- **Glitter:** metal comes out black in the colour pass, so sequins are drawn as rows of scales.
- **Tears** are widened and drawn white with a line round them. As thin as in the scene they look like running make-up.
- **A street seen the wrong way round:** `turned()` in `shots.py` mirrors who stands where and the cameras, and leaves the houses and all lettering alone.

## Chapter 14, Shell Game
`film14/` stands on The Cut's film, with the border, Nana and the street from Duty Free and his office from Noise Complaint. 34 pages with the cover, all roughs so far, no film of its own. [Its hand-off](../film14/HANDOFF.md) has the steps. Its ink rules are the `BOOK=='14'` lines in `ink.py`; it shares chapter 2's.

- **Under a frog's chin is the mouth of the person he is built on.** In bright light it shows. `Set.make()` in `film14/film.py` cuts it away, use that for any new frog scene.
- Frog eyes are inked as white with a black pupil lying down, so close-ups can act.
- His gun is nickel, theirs is `loot.blackgun()`. Bullets (`RedBrass`, `RedLead`) are always red.

## Chapter 15, Tunnel Vision
`film15/` stands on Root Cause's film, with people from Business Is Good and Noise Complaint, and Mr. Finley from chapter 13. 36 pages with the cover, all roughs so far, no film of its own. [Its hand-off](../film15/HANDOFF.md) has the steps. Its ink rules are the `BOOK=='15'` lines in `ink.py`.

- **A reflection** is a mirrored copy of the person behind the window (`scenes.mirror()`), and a balloon with `kind='mirror'` is printed the wrong way round.
- **Black clothes in a black tunnel** need `rim=(...)` in the panel: a white edge round those people.

## Chapter 17, Shelf Life
`film17/` stands on Root Cause's film, with Daniel and the unicorn from Mane Street, Todd, Nana and the mall cop from Business Meh, and the props of chapters 11 and 13. 40 pages with the cover, all roughs so far, no film of its own. [Its hand-off](../film17/HANDOFF.md) has the steps. Its ink rules are the `BOOK in('17','18')` lines in `ink.py`; chapter 18 shares them and `lot.py`.

- **A shopping cart needs few, thick wires** (`lot.kit()`). The film's cart prints as a black box.
- **Everybody's skin, hair and suit has its own material name** (`named()` in `film17/film.py`: `Skin_daniel`, `ToddSuit`), so `face={'Skin_daniel':.34}` draws one face and a suit gets one tone.
- **Words on signs and tags** use `PkInk`, `PkInkR` or `LtW`. The outline stays away from those.
- A sign behind a face eats the face: on the last page the camera is low, so that the unicorn's head is against the sky.

## Chapter 18, House Arrest
`film18/` stands on Root Cause's film, with chapter 16's `house.py` and chapter 17's `lot.py`. 48 pages with the cover, all roughs so far, no film of its own. [Its hand-off](../film18/HANDOFF.md) has the steps. Its ink rules are the `BOOK=='18'` lines in `ink.py`, after the ones it shares with 17.

- **Two people in the same kind of suit** share a material, and one paints the other. Rename one (`ChiefSuit` in `named()`).
- **Chief Eel needs a three-quarter view.** From the front his head has no shape.
- **A full page is tall:** the lens counts for the height, so take a longer one than for a wide panel, or everybody is tiny.
- **An evening** is `NI` in `panels.py`: darker paper and floor, and a black pane behind the window.

## Chapter 19, Some Assembly Required
`film19/` stands on chapter 18's folder: `setup.sh` in it makes the workspace, and its `film.py`, `scenes.py` and `letters.py` import chapter 18's and add to them. 40 pages with the cover, all roughs, no film. [Its hand-off](../film19/HANDOFF.md) has the steps. It shares the ink rules of 18.

- **Aim a little above the mouths** (`look` z 1.4 to 1.6 for two people who stand), and the balloons have room over the heads.
- **Half a flat thing** needs its faces cut up first (`fine()` in `scenes.py`), because `melt` takes whole faces away.
- **Salandra sitting on the floor** wears a second piece of dress over her legs (`lap`).

## Chapter 20, Bank Run
`film20/` stands on chapter 19's folder in the same way. 36 pages with the cover, all roughs, no film. [Its hand-off](../film20/HANDOFF.md) has the steps. It shares the ink rules of 18, and so will the rest of Volume 4 (`BOOK` 18 to 24 in `ink.py`).

- **A building that walks** is `bank()` in `bank20.py`: a body, and four columns with a knee. A pose is the height of its floor, its tilt, and where each foot is.
- **A tall page with a big thing on the ground:** camera low, look high, or half the page is road.

## Chapter 21, Odd Jobs
`film21/` stands on chapter 20's folder in the same way. 36 pages with the cover, all roughs, no film. [Its hand-off](../film21/HANDOFF.md) has the steps.

- **A day in three pictures:** page 26 keeps the camera and him where they are, and only the clock, the Snail and what is missing change (`hours()` in `scenes.py`).
- **A person as a statue** is `marble()` in `jobs21.py`: the same body, in one grey.

## Chapter 22, Flipped
`film22/` stands on chapter 21's folder in the same way. 34 pages with the cover, all roughs, no film. [Its hand-off](../film22/HANDOFF.md) has the steps. It has blue as well (`BL` in `ink.py`), for Melikoi in the background.

- **He stands behind the grill and faces us,** so a question and the one who is asked are in one picture with his face.
- **One thing in two states** reads by its tone: a raw patty is red, a flipped one grey with black stripes, a burnt one black.

## Chapter 23, A Form of Shrimp
`film23/` stands on chapter 22's folder in the same way. 32 pages with the cover, all roughs, no film. [Its hand-off](../film23/HANDOFF.md) has the steps.

- **A thing that runs out** is the clock of a chapter: the form burns from the top down, so how much of it is left tells the time in every picture.
- **One person in both chairs:** the same picture twice, he at the left end and then at the right end, and somebody in the middle who looks from one to the other.

## Chapter 24, Family Style
`film24/` stands on chapter 23's folder in the same way. 38 pages with the cover, all roughs, no film. [Its hand-off](../film24/HANDOFF.md) has the steps.

- **A photograph** is a picture of its own with a white edge and four corners on black, drawn by `PHOTO()` in `letters.py`. Who talks stands outside the photograph, so the balloon's tail leaves it.
- **Two shrimps who talk on a couch:** the wide picture from the front, then each of them close, from the side that the other one sits on.

## Farty Boys, the second bonus comic
32 pages with the cover, 73 panels, in `filmfb/`, made from the finished film's scenes. Set up `farty-boys` with `setup_film.py --to ~/w`, rename its `film/` to `filmfb/`, lay `source/filmfb/` over it, and link the shared scripts from `source/film/` into it (`melt.py`, `spag.py`, `trim.py`, `screenbook.py` and `sheets.py` too). Its `film.py` is the film's with `R.A=A; R.T=T; R.THING=THING; R.hits=[]` added before `R.go=tick`. `BOOK` is `fb`. It shares chapter 7's ink rules (`NC` in `ink.py`), because it has the same people and the same band.

- **What is sung is on a red ribbon with notes, what is spoken is in a bubble.** `('song', place, words, size, dict(tip=who, rot=, notes=))` in `letters.py`, drawn by `song()` in `page.py`. Words made of spaces give an empty ribbon: that is the mime singing.
- The words of the song are Ken's, with his commas. Do not add to them or put them in another order.
- `rim=('k','j')` in a panel draws a white edge round these people. Black uniforms vanish in front of the black band without it. Dancers also read well on flat white or red `ground`.
- Sides: while the police listen, she is on the left and he is on the right. Once they dance, he is on the left and she is on the right, as in the film.
- `crowd()`, `finale()` and `lastset()` in `panels.py` move everybody closer together, so that seven people fit on a tall page.
- The police car bounces on page 16 in three panels side by side: down, up, down (Ken, December 29: one picture of the car was not enough). The camera stays where it is. `bounce()` in `panels.py` lifts, tilts and flattens the car and puts its shadow on the road, which is what shows how high it is.
- His tail reads as a tail only from the side with the whole fan in the picture (page 22). From behind it reads as something else, so it is hidden on page 20.
- Lines the film does not have: "He was exactly as loud as ever.", "So the police went to say something.", and "Two verses.", which answers "One verse."
- It has the last place in `SPAN` in `trim.py`, after Fresh Pasta, so no other page number moved.
- Pictures with everybody in them need about 4 GB: render two at once, the others three.
- The inked pictures are in [`print-art/farty-boys`](../../print-art/), so the words can change without a render.

## Chapter 9, Market Price
36 pages with the cover, 89 panels, in `film9/`, made from the finished film's scenes. Set up `market-price` with `setup_film.py`, rename its `film/` to `film9/`, lay `source/film9/` over it, and link the shared scripts from `source/film/` into it. `BOOK` is `9`. `film9/film.py` and `hunt.py` are the film's with the places for the lettering added; `market.py` has a price board and a coat that read in ink.

- The chapter is in Volume 2, so its page numbers start at 91 (`FIRST` in `trim.py`). Change that number if the plan of the book changes, and run `page.py` again. Nothing needs a render.
- Red is for him, his last bullet, the noisy man's things, the prices, the crime line and the fire. `burn` in a panel makes the sky glow, from the first page until the BANG. After it the sky is black, except for a rest of the glow on page 33.
- Blue is a second colour to use when a picture needs one. Here it is the spaghetti line and its label on the price chart (`chart` in `market.py`, `blue` in `ink.py`), so the chart has a red line and a blue one.
- Walls, pavements and kerbs are pale: the `pale` list in `ink.py`, with steps from `.24` down to white. Dark skin is two steps darker than any wall, so no face has the same dots as the building behind it. `pale=(...)` in a panel changes the steps, `pexp` how fast they get lighter.
- Everyone in a panel, and what they hold, has a white edge where something farther away is behind them. `ew` is its width, `edge=('name',)` adds other things.
- `face={'Skin.001':.32}` in a panel draws one person's face by its form, not by the light in the scene: dots half the size of a wall's, black brows, nostrils and mouth, white eyes, a shadow under the jaw. The number is the tone of the skin, `0.` for pale skin. `fhair=1.35` makes the hair black with white strands. Use it for every face that gets lost in dots, first of all on dark skin. On dark skin it puts no white below the eyes, so the lips never turn white.
- `set=APART` moves the two burglars on page 1 away from each other. When two people in the same clothes cross in a picture, leave a gap between them.
- A frightened face needs more than the film's face has. `SCARE(...)` in `panels.py` opens the eyes and the mouth, `fear=1` draws tiny pupils in white eyes and takes the eyebrows off, and `BROW`, `CREASE`, `SWEAT` and `GLOOM` in `letters.py` draw brows that go up in the middle, creases, drops and the dark strokes over the forehead.
- `flash` in `letters.py` puts a white burst behind something small that has to be seen, such as the microphone on page 27.
- `flat={'Asphalt':.13}` in a panel gives a material one even tone, for a calmer ground.
- The burglars' and the mime's stripes are read off the cloth's own colours. The police wear the same cut in black, so do not paint that suit one colour.
- `turns.plain(...)` hides everything that is made of a material, such as a cymbal in front of a face.
- The bang is drawn in `letters.py`: `bangs()` for the shot, `wave()` for the rings that go through the street and over the city.
- `lw=.62` on panels with a whole body of noodles. With thicker lines hundreds of strands close up and go black.
- Shrimp is on the left and whoever he talks to is on the right, also in the close-ups.
- Show the pages at `SC=.4` first and wait. Ken says when the print size is drawn: one last pass for the whole chapter, after everything is approved.
- A picture that reaches full size takes 500 MB on disk before it is inked. Render five, ink them, then the next five.
- Words that the film does not have: "One button. One noodle." and "I went to see the chief." (page 8), "Lint" and "Button" (7), "Let's find out." (26), "Give me back my sack!" and "Which one?" (31), "It rained that night." and the officer's "Yummy!" (33).
- The inked pictures are in [`print-art/chapter-9`](../../print-art/), so the words can change without a render.
