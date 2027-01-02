# Characters

Each entry gives the code that builds the character and the film to copy it from. "Second Opinion" and "Business Meh" hold the newest copies of most of the cast. Voices are in [VOICES.md](VOICES.md), personalities in the [wiki](../wiki/README.md). In the code the clown is `clown`, the Manhole Man is `Snake`, and so on; the names in this table are the ones the wiki uses.

## Regulars

| Character | Code | Copy from |
|---|---|---|
| Cheeto Clown | `oldcast.clown()` | second-opinion |
| Cheeto Clown, giant rug Leviathan | `levi.py`, class `Levi` | rugnarok |
| Manhole Man | `oldcast.Snake`; standing anywhere with working arms, `Cast.snake` in `film.py` | second-opinion; ghost-toasters |
| Sushi Man | `people.chef()`, knife and sushi in `props.py` | second-opinion |
| Pig Man | `folk.pig()`, extra legs `folk.pig_legs`, tandem `bike.Tandem` | second-opinion |
| Pig Man in a shower cap and trunks | `wpig.py` | well-well-well |
| Pig Man muddy, dripping, pressed flat in a garment bag on a hanger, or in a tracksuit | `dco.pig`, `tracksuit.py` | dry-clean-only |
| Cheeto Clown in a white tracksuit that turns orange | `dco.clown`, `dco.dust` | dry-clean-only |
| Pig Man with a second head, or lying in a sandwich | `folk.pig_head()`, `folk.neck_tube()`; `prone_pose` in `film.py` | lunch-run |
| Shrimp Detective | `shrimp.shrimp()`, revolver `shrimp.revolver()` | second-opinion |
| Salandra, his wife | `opinion.salandra()`; as noodles, `home.Wife` | second-opinion |
| Melikoi, the blue shrimp | `mel.melikoi()`, eye beams `mel.Beams` | second-opinion; in a paper hat, `v3.melikoi(dict(cook=1))`, doreens-diner |
| The relatives of Melikoi (an uncle with a mustache, two aunts, three cousins) and Shrimp Detective's tall grandmother, only in photographs | `family24.MAKE` in [models/manga/source/film24](manga/source/film24/family24.py) | manga chapter 24, Family Style |
| The masked shrimp of the old newspapers, in grey; Melikoi's mother in the present, with her dark glasses (`wears()`) | `news30.robin()`, `news30.wears()` in [models/manga/source/film30](manga/source/film30/news30.py) | manga chapter 30, Old News |
| Dennis the moth lawyer | `moth.dennis()`, wings `moth.Wings` | second-opinion; eating the evidence in dennis-attorney-at-law |
| Judge Berber, the Prosecutor | `gown.judge()`, `gown.prosecutor()` | second-opinion |
| Moray Eel, Chief Eel | `eel.eel()` | second-opinion |
| Yakuza Frogs | `frogs.frog('boss')`, also `'deal'`, `'big'`, `'small'` | business-meh; the boss in mess-him-up, with better eyelids. Names and marks since manga chapter 14: Lime is the dealer (`deal`), always in a visor; Rock Salt is the big one (`big`) and says "Rivet", never "Ribbit"; Dart is the small one (`small`), lighter grey suit, one blind white eye without a pupil and a plain scar below it; the Boss. `frogid.mark(h, kind)` in `manga/source/film14` puts the visor and scar on |
| The Snail | `snail.Snail`, what he steals `loot.py`; on the ground with a shop on his back `place.snail()` | business-is-good; robbing a shop in please-hold, with somebody's wallet in mess-him-up |
| The Zebra | `zebra.zebra()`, cane `zebra.cane()` | business-is-good, not-beans, off-the-table |
| Nana, Todd | `nana.nana()`, `nana.todd()` | business-meh, arms-length (Todd) |
| Blind Cyclops | `cyclops.cyclops()` | second-opinion, time-out, living-records |
| Daniel | `cast.json`, built by `character.Human` | mane-street |
| Unicorn | `unicorn.py`, mesh in `assets/shared/unicorn.npz` | mane-street; as a customer, not-beans |

## One film so far

| Character | Code | Copy from |
|---|---|---|
| Business Meh, the giant hairless cat | `cat.meh()`, his slime `slime.py`; slime that runs over the edge of a table `wash.Curtain`, talking with his hands `shots.wavy()` | business-meh, arms-length, off-the-table |
| Business Meh's assistant, plum suit and short afro | `film.make('a')`, from `uniform.man()` | off-the-table |
| Nug the nugget, Fry | `nug.Nug`, `nug.Fry` | nugget |
| The seagull | `gull.Gull` | nugget |
| Dylan and Brenda, restaurant crew | `staff.dylan()`, `staff.brenda()` | nugget |
| Pancake Man | `pancakeman.py`, class `Stack` | short-stack; with a coffee, floating or upside down, `pancake()` in `mortgage_acts.py`, an-arm-and-a-leg |
| Gold Suit Man, who comes apart | `man.man()`, `man.split()` | business-is-good; paying with an arm and a leg, `gold(lost=, lose=)` in `mortgage_acts.py`, an-arm-and-a-leg; one arm or leg that moves by itself `deal.Limb`, off-the-table; one loose arm or leg, `place.part('legL')`, now-with-ham |
| Bernard, who owns the restaurant Chez Bernard; his waiter is from duck-machine | `bern.bernard()`, `bern.waiter()` in [`manga/source/filmfl`](manga/source/filmfl/bern.py); in color, singing, `place.bernard()` in [`now-with-ham`](films/now-with-ham/film/place.py) | the manga's Floppy Business; now-with-ham |
| Fire Chief, Brenda, Kevin | `crew.chief()`, `crew.brenda()`, `crew.kevin()` | job-security |
| The man with one bomb, and his bomb | `bombman.man()`; placed over his head by `bmb()` in `shots.py` | one-bomb |
| The talking fire extinguisher shop | `bombman.Face` | one-bomb |
| The delivery man, brown uniform, PRONTO on his chest, a clipboard | `house.delivery()`, `house.clipboard()`, `house.pillow()` | housewarming |
| Spaghetti Hands | `paws.man()`, hands `paws.Paw` | finger-food, mess-him-up |
| Eye Witness | `ew.witness()`, in other clothes `wear.wit()` | second-opinion, how-do-i-look, dancing in shrimp-dance |
| Tony's pizza cook, paper hat and mustache | `pizza.cook()` | i-saw-that, with angry eyebrows and shouting in tonys-pizza |
| Rug Exchange salesman, plaid suit and loose hairpiece | `rugs.MAKE['r']`, hairpiece `rugs.toupee()` | rug-exchange |
| Doctor, surgeon, psychiatrist, rocket scientist, hot dog vendor | `opinion.py` | second-opinion |
| The noisy man and his one-man band | `noise.noisy()`, `noise.Band` | noise-complaint |
| Bongo player, woman with chips, librarian, mime, man who looks loud, man in the loud shirt, man with a baguette, man with the elbows of a drummer | `noise.py`, by letter in `noise.MAKE` | noise-complaint; the mime dances in shrimp-dance and sings a duet in say-it-out-loud, both in silence: he never speaks (Creator); the woman with chips in time-out, where they go soggy; the man in the loud shirt sells gummy bears in gummy-bear-emporium; the woman with chips loses a song in living-records |
| Two police officers | `noise.hecop()`, `uniform.cop()` | noise-complaint, dancing in farty-boys and farty-boys-promo, singing in please-hold; i-dont-know |
| Two more police officers, and a burglar with one very good note | `place.third()`, `place.big()`, `place.burglar()` | please-hold, i-dont-know |
| Juggernaut, a chinchilla the size of a wardrobe, with a red handbag. Her fur takes spaghetti shots and there is always more of it | `jugg.juggernaut(spots=...)`, eyelids `jugg.lids()`, handbag `jugg.bag()` | i-dont-know |
| The cricket | `noise.cricket()` | noise-complaint |
| The bullet tree, which talks | `roots.tree()`, face `hunt.visage()` | root-cause |
| Burglars with a sack that says NOT MINE | `hunt.burglar()`, `hunt.sack()` | root-cause |
| A man who sells spaghetti out of his coat | `market.dealer()`, `market.Coat` | market-price |
| Mr. Noon, the gunslinger with a clock for a head | `noon.man()`, `noon.Noon` | lunch-ends-at-two; sitting on a bench in shrimp-dance, on a stool and singing in say-it-out-loud; bearded, then grey and hollow, in time-out; the first customer of living-records, and dancing there |
| Doreen the waitress, her beehive and the bees | `noon.doreen()`, `noon.Bee` | lunch-ends-at-two; selling, doreens-diner; dancing in shrimp-dance; say-it-out-loud; time-out |
| Vice Principal Void, a dark void who tells people what they are doing wrong: a hole full of stars with half-moon glasses, a pencil in its bun and one very long finger. "We do not point." It would like the last slice of pie, and says so to nobody. It has a napkin and its own fork. After a holiday it is full of sunset. Runs Living Records, the shop where you hear a song for the last time, and sings [its song](films/living-records/) | `void.Void`; the hole in the floor `void.hole()`, the way down and up `void.fall()`, `void.lift()`, grey and hollow `void.hollow()`, napkin `extras.bib()`, fork `extras.fork()` | time-out, living-records |
| The Living Records: soprano (red), alto (yellow), tenor (teal), bass (purple), the one that gets played (pink) and the gold one. Records with a face on the label, gloves and little red shoes, who sing themselves and go grey once they have been heard | `records.Rec` | living-records |
| The goat who drove here, in glasses and a tie, once a businessman | `bar.goat()`, `bar.tie()`, a mouth that opens `bar.jaw()`, a mouth that sings `acting.singer_mouth()`, singing from a recording `acting.goat()`; as a man `film.py`, `specs` | hold-the-pastrami, singing in say-it-out-loud, in the line, and eating the last slice of pie, in time-out; eating the last record, and then singing it, in living-records |
| Madame Hem, who runs the clothes shop with the runway, with a tape measure round her neck | `wear.hem()` | how-do-i-look, please-hold |
| The captain of Cranberry Air, who never lets go of his microphone, later a duck in his cap | `cast_air.MAKE['c']` | in-flight-meal |
| The flight attendant in a red pillbox hat, later an ostrich in it | `cast_air.MAKE['a']`, `birds.Ostrich` | in-flight-meal |
| A hen with a napkin round its neck, once a businessman | `birds.Hen` | in-flight-meal |
| A penguin in a sleep mask and a neck pillow, once a trucker, who sleeps through all of it | `birds.Penguin` | in-flight-meal |
| Sushi Man as a giant whale, with his headband, topknot, beard and apron | `birds.Whale(who='sushi')` | in-flight-meal |
| A giant whale that used to be three people, in a napkin, a sleep mask and a little red hat; made for the second cut, not in the film now | `birds.Whale` | in-flight-meal |
| Sushi Man, flying: anybody in the air, flapping, falling or not minding | `fly.Fly` with `flap`, `flail`, `still`, `bob` | in-flight-meal |
| Fat Rat, a rat in a velvet suit | `rat.rat()` | mood-lighting, cant-stop-the-magic |
| Disco Toad, warty and covered in mirror tiles | `toad.toad()`, `toad.twinkle()` | mood-lighting |
| Hotel clerk in a red cap | `sets2.clerk()` | mood-lighting |
| Gary the vending machine | `gary.Gary` | duck-machine; selling ducks in garys-snacks |
| Denise and the ducks | `ducks.Denise`, `ducks.Duck` | duck-machine |
| Haunted Blender | `haunt.Haunt` | return-window |
| Haunted toaster, fridge, washer, stove, microwave, kettle | `kitchen.py` | ghost-toasters |
| The Gamer, the kicker | `cast.gamer()`, `cast.kicker()` | second-opinion |
| Taco Shoes Guy | `troupe.py`, shoes `food.taco` | shell-company, cant-stop-the-magic |
| The skaters, in helmets and pads: a thin man of sixty who reads every sign, Bro with a ponytail, and Dude, who is large, has a moustache and worries | `place.skater('man')`, `place.skater('bro')`, `place.skater('dude')` | cant-stop-the-magic |
| Rats, the small kind, by the hundred | `rats.mesh()`, `rats.put()`, poses `run`, `leap`, `stand` | cant-stop-the-magic |
| Dot, Nelson, Kaylee | `crowd.py` | loose-change; Dot sells in suds-and-duds; Nelson at breakfast next door in an-arm-and-a-leg; Nelson loses his pickles, without a word, in a-regular-guy |
| The regular guy, who lives in the sewer and eats your pickles: bald with a few long hairs combed over, blue shirt, khaki trousers, of normal length. Not Manhole Man | `reg.man()` | a-regular-guy |
| Ferris wheel man, coaster man, booth barker (straw hats, red bow ties) | `park.wheelman()`, `park.coasterman()`, `park.barker()` | manga chapter 11, `manga/source/film11` |
| Mr. Finley in his go-kart, Dry Eye Eel, as plain meshes for the manga | `town.guest()`, made by `avatars/bake_fin.py` and `bake_eel.py` | manga chapter 13, `manga/source/film13` |
| Crab family and Manhole Man in a manga street | `town.crab()`, `town.snake()` | manga chapter 13 |
| Captain Couture and Officer Cuff, the Fashion Police | `fashion.captain()`, `fashion.officer()`, boots `fashion.boots()`, car `fashion.car()` | manga chapter 10, `manga/source/film10` |
| Socks and sandals man, woman wrapped in tape, man in a tiny barrel, the worst dressed man in the city | `fashion.sockman()`, `stripewoman()` with `wrap()`, `barrelman()`, `worst()` | manga chapter 10 |
| Golden scissors, empty boots, pile of trench coats, fashion ticket, pink radio | `fashion.py` | manga chapter 10 |
| The frogs' black revolver, red bullets, box of shop bullets, gun permit, giant fork, naan, calendar, loose police cap, his hat without him | `loot.py` | manga chapter 14, `manga/source/film14` |
| Ticket inspector (cap, dark uniform with TICKETS on it) | `subway.inspector()` | manga chapter 15, `manga/source/film15` |
| Shrimp Detective's living room, kitchen, yard and front path; his red apron, feather duster, vacuum cleaner, coat stand, rug, dinner table, cookie jar, recipe card, fly, dented trash can, pieces of the vase, mirror | `house.py` | manga chapter 16, `manga/source/film16` |
| Mr. Finley's son as plain meshes, in five poses | `house.kid()`, made by `avatars/bake_kid.py` | manga chapter 16, `manga/source/film16` |
| Extreme Big Market, its parking lot, carts and cart return; Daniel, the unicorn and Shrimp Detective in a red apron for the manga | `lot.daniel()`, `lot.unicorn()`, `lot.apron()` and the rest of `lot.py` | manga chapter 17, `manga/source/film17` |
| Cookie jar with a gun in it, grocery list, crayon hundred, fridge, hat peg, rope, handcuffs, ironing board, iron, crime scene tape, a three-course dinner, and the wind as spaghetti | `arrest.py`; the house with a street window that empties, `home18.room(gone=0..4)` | manga chapter 18, `manga/source/film18` |
| A bad corner store from outside and inside, with its till; Deb the cashier for the manga; milk and eggs; a shop basket; his car's dashboard with the gun on it | `corner.outside()`, `corner.inside()`, `corner.till()`, `corner.deb()` and the rest of `corner.py` | manga chapter 18, `manga/source/film18` |
| Supermarket shelves, price tags, ketchup, eggs, spaghetti boxes, a pyramid of beans, his shopping list, the sign ALL SHOT MERCHANDISE MUST BE PAID FOR, red bullets | `shop.py` | manga chapter 17 |
| Bean Can Woman in her can, for the manga | `beanlady.beanlady()` | manga chapter 17, `manga/source/film17` |
| Giant plush bear | `park.bear()` | manga chapter 11 |
| Granny, gym guy | `folk.granny()`, `folk.gymbro()` | second-opinion; the gym guy goes red, steams, glows and flies in mess-him-up (`fight.py`); Granny in a long skirt, `v3.granny()`, sole-mates-shoes |
| Navy SEALs | `people.seal()` | omakase |
| FBI agents | `crew.py` | the-bowl |
| Businessman, foodie, trucker in the diner | `cust.py` | business-meh |
| The Sole Mates salesman, in pink and in tears | `v3.seller()` | sole-mates-shoes |
| Shrimp Detective in a tracksuit, mannequins in tracksuits, anybody in a tracksuit in any colour | `trk.Shr()`, `trk.mannequin()`, `trk.body(colour)` | tracksuit-suits |
| A guy, who sells gummy bears: the man in the loud shirt with a name tag that says A GUY | `gum.guy()`; sitting, hiding behind the counter and with one eye shut, `trap.py` and the shot list of bear-trap | gummy-bear-emporium, bear-trap |
| The Tracksuit Crab and Dry Eye Eel, alive in a film kit scene, and their arms alone, as long as needed | `crab.Crab`, `dryeel.make()` with the folder `dry/`, `gum.Arm` | gummy-bear-emporium, dry-clean-only; bear-trap, where `trap.Path` leads the eel's neck through the room and lumps of gummy bear go along it |
| Officers, guards, mall cop | `uniform.py` | business-meh |

## In the avatar films

These use the tools in [AVATAR-FILMS.md](AVATAR-FILMS.md) and cannot be mixed with the modules above without work. Dry Eye Eel, his gummy bears and the Tracksuit Crab have been: [`dryeel.py` and `crab.py`](films/tracksuit-suits/film/README.md) put them into a film of the other kind. People there are `cast.Actor`.

| Character | Code | Copy from |
|---|---|---|
| Mr. Finley | `cast.Fin`, his head `fish.FishHead` | burger-crash |
| Mr. Finley on fire, and his cigarettes | `burn.burning()`, `burn.Cig`, painted by `fx.py` | burger-crash |
| Shrimp Detective, and Mr. Finley falling to pieces as spaghetti, as moving plain meshes for the avatar kit | `mv()` and `pile()` in `bps.py`, made by `move_bps.py` and `spag_bps.py` | bass-pike-and-roe |
| Mr. Finley's family | `home.family()`; `fam.family()` is the newer copy, for outdoors | eel-cave, wanted |
| His boss, Dave | `cast.people()` | burger-crash |
| Dry Eye Eel | `eel.Eel`; fried, `bear.fried()`; second jaws, `bear.EelJaws`; without his eyes, `film.gone()` | burger-crash; final-form; blind-spot |
| Dry Eye Eel as a cave | `cave.py` | eel-cave |
| Tracksuit Crab and his family | `crab.Crab('dad')`, `'mum'`, `'teen'`, `'kid'` | gummy-hoard |
| Tracksuit Crab as a puddle | `puddle2.Puddle`; in a bucket, `bear.Bucket` | burger-crash; final-form |
| Tracksuit Crab as a gummy bear | `bear.BearCrab` | final-form |
| Manhole Man, called Sewer Man here | `cast2.SewerMan` | final-form |
| Gnomes | `cast2.Gnomes`, `cast2.Gnome` | final-form |
| Bean Can Woman | `cast2.Clerk`; in the bathroom, `bath.py` and `cast.make_woman()`; in her can and a shower cap, `cast3.beanlady()` | final-form; bean-can-woman; not-beans |
| Barb, checkout 1 at Mane Street Market | `cast3.barb()` | not-beans |
| Channel 8 News Anchor | `cast2.Anchor` | final-form |
| Spaghetti Hands in a polo shirt | `chars.make_man()`, `noodles.Noodles`; as the notary, `cast2.Notary`; as the eye doctor, `film.doc()` | spaghetti-hands; final-form; blind-spot |
| The cop | `chars.make_cop()` | spaghetti-hands |
| Firefighters | `crew.crew()` | final-form |
| Deb, shopkeeper and cashier | `props.deb()` | gummy-money |
| Three llamas, the giraffe | `llama.py` | one-seat |
| Jester Anteater | `jester.Jester` | force-of-habit |
| Baker, guard, mother, king, man with a chicken; the baby | `people.py`; `people.Baby` | force-of-habit |
| Toothpaste goose | `goose.Goose` | goose-toothpaste |
| White hen | `chicken.Chicken` | the-other-side |
| Terrier | `dog.py` | bean-can-woman |

## Animals

`assets/animals/` has painted meshes: bear, dachshund, duck, frog, goat, goose, llama, pig, raccoon, rooster, tortoise, and a seal. `animals.animal('goat')` loads one, `animals.soldier('goat')` gives it a helmet (tandem, omakase and the-bowl have the module). They have no walk cycle, so they turn, nod and hop. `ox.py` has an ox that walks, and `sea.py` in a-regular-day has koi and an octopus.

## Make a new person

`people.Person` takes a dictionary: age, sex, build, skin, hair, clothes. `kit/human/catalog.json` lists every body, skin, hairstyle and outfit. A new head goes on top of such a person: look at `frogs.py`, `eel.py`, `cat.py` or `shrimp.py`, which all do it the same way.
