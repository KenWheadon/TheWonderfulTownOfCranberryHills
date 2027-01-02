# Sets, props and effects

Copy the module from the film named here, with the modules it imports. Arguments are in [CODE-INDEX.md](CODE-INDEX.md), and for the [avatar films](AVATAR-FILMS.md), which are the last rows of each table, from spaghetti-hands on, in [AVATAR-CODE-INDEX.md](AVATAR-CODE-INDEX.md).

## Places

| Place | Code | Film |
|---|---|---|
| Loft living room at sunset | `film.py`, `last_light.json` | last-light |
| Supermarket front, car park, carts | `setpieces.py` | mane-street |
| Rug Exchange, ticker, street with a real manhole | `street.py` | rug-pull-3 |
| Brick tunnel, stone chamber, glowing thread | `under.py` | rug-pull-3 |
| Sushi bar at night | `setroom.py` | omakase |
| Sushi bar with a long counter, signs and a door to the night street | `bar.room()` | hold-the-pastrami |
| Clothes shop with a runway, a curtain, a counter, rails of clothes and a street outside, all made in code | `shop.build()`; `dim=` turns the house lights down | how-do-i-look |
| The sky over town: painted clouds, the town from any height, the coast and the sea, all made in code | `air.sky`, `air.cloud`, `air.town`, `air.sea` | in-flight-meal |
| Cranberry Air: the airliner from outside, its cabin with seats and a trolley, all made in code | `air.airliner`, `air.cabin`, `air.trolley` | in-flight-meal |
| Misty koi garden, house, market street, rice-field road | `place.py` | a-regular-day |
| Living room with a giant console | `gear.py` | portable |
| Country road, shoe shop street | `sets.py` | tandem |
| Country road with a billboard, trees and sky, all made in code | `sets.py`, `lrset.py` | lunch-run |
| Shop street by day that can run downhill | `town.town()` | lunch-run |
| Shop street by day with a bus stop: a bench, a sign on a pole, names on the shops as you like, and an open manhole | `place.stop()`, `place.street()`, `place.manhole` | shrimp-dance |
| A little house in a garden that rises, sinks into its own pond and flips, with a board for the mortgage rate and a kitchen that can fill with water and turn over, all made in code | `mortgage.house()`, `mortgage.ground()`, `mortgage.board()`, `mortgage.kitchen()` | an-arm-and-a-leg |
| Doreen's Diner on karaoke day: a stage with a foil curtain, an amplifier, microphones, spots that take turns, and a karaoke screen whose words light up on the beat | `place.build()`, `place.screen()`, `place.stage()`; `place_n.py` | say-it-out-loud |
| Doreen's Diner with a line in front of the counter: a pie stand, a wall clock with a second hand, a hanging sign that says PLEASE WAIT YOUR TURN | `place.diner()`, `place.clock()`, `place.pie()`, `place.turn_sign()` | time-out |
| The shadow dimension: stars for ever, one corner, one chair | `place.shadow()`, `place.chair()` | time-out |
| Living Records, a record shop: a counter, sleeves of songs nobody can recall, jars on every shelf, a front with a door and a window seen from both sides, and the back room at night with a wall of jars | `place.py`: `B` the shop, `F` its street side, `E` from outside, `N` the back room | living-records |
| Police station: a desk with five telephones, a cell with a door that swings, a WANTED poster, DAYS SINCE THE LAST SONG | `place.station()` | please-hold |
| Skate park: a half-pipe to ride on, decks with rails, a bench, a storm drain, a sign with three rules | `place.pipe()`, `place.prof()`, `place.bench()`, `place.drain()`, `place.rules()` | cant-stop-the-magic |
| Police station with bars that bend while you watch: her outline, curtains, a bow, or gone; a sign with DAYS, HOURS or MINUTES SINCE THE LAST ESCAPE | `place.station(bars=..., to=..., unit=...)` | i-dont-know |
| Madame Hem's clothes shop, with less and less in it | `place.shop(gone=...)` | please-hold |
| Mane Street Market, a supermarket: a checkout with a moving belt, a till with a screen, sliding doors, a self checkout, a sign that says THE SCANNER IS ALWAYS RIGHT, a pyramid of cans, a wall of padlocks, and a bean aisle by day and at night with the lamps going off | `market.front()`, `market.locks()`, `market.aisle()`, `market.Till` | not-beans |
| Laundromat | `laundro.py` | loose-change |
| Shop street, marble bank hall with a live ticker | `bank.py` | no-standing |
| Big store with a returns desk | `store.py` | return-window, arms-length |
| Reacher grabber with its tag, returns counter that can float, yellow WAIT HERE line, price scanner, stamp and form, receipt in a breast pocket | `reach.py` | arms-length |
| Candle-lit restaurant | `resto.py` | duck-machine |
| Courtroom | `court.py` | no-standing |
| Downtown avenue with broken towers | `town.py` | rugnarok |
| Retro kitchen | `kitchen.py` | ghost-toasters |
| Stunt bowl arena, with crowd | `bowl.py`, `crowd.py` | the-bowl |
| Wet night street, detective's office, chief's office | `noir.py` | second-opinion |
| Dining room | `home.py` | second-opinion |
| Clinic, operating theatre, hospital corridor, rocket lab, launch pad, space, hot dog cart | `opinion.py` | second-opinion |
| Library with a counter | `noise.library()` | noise-complaint |
| Moonlit hill, woods, a hill cut open to show the roots, tunnel, cave | `roots.py` | root-cause |
| City on fire | `hunt.city()` | root-cause |
| Street with small fires, spaghetti price board, dial that goes past LOUD, shock wave, spaghetti rain | `market.py` | market-price |
| Reading room at night, hotel front, hotel lobby with a desk and key rack | `sets2.py` | mood-lighting |
| Diner by day, from both sides, with a door, a hatch and a street outside | `room.build()` | lunch-ends-at-two |
| Tower with twenty numbered floors, a night skyline, the moon, and a roof at the top | `party.tower`, `party.skyline`, `party.moon`, `party.ledge` | farty-boys-promo |
| One-man band with speakers, gong, megaphones and a chainsaw, on the night street | `noise.Band` | noise-complaint; farty-boys, where it plays on the beat and `sign=` and `head=` change the neon and the drum |
| Gambling den | `den.py` | the-cut |
| Border post, shopping street, mall | `places.py` | duty-free |
| Museum, Nana's living room | `rooms.py` | on-my-break |
| Purple house, 1970s front room | `house.py` | nobody-in-my-house |
| Diner | `diner.py` | short-stack |
| Meadow with a bathtub, stone well, inside of a well | `wset.py` | well-well-well |
| Main Street with any shop names, fire engine | `town.py` | job-security |
| Fast food restaurant, lobby, car park at sunset | `rest.py` | nugget |
| Corner office, boardroom | `office.py` | business-meh |
| Concert stage with a grand piano, sunny street | `concert.py` | finger-food |
| Suburban street, red hatchback inside and out, police car | `env.py`, `car.py` | spaghetti-hands |
| Pizza shop | `shop.py` | sewer-man |
| Sunny bathroom, news desk | `bath.py` | bean-can-woman |
| Mr. Finley's office | `office.py` | fish-businessman |
| Two sides of a busy street, cars, fish truck | `street.py`, `car.py` | the-other-side |
| A paper banner to drive through, paper that burns from a point, stacks of paper that burn down to ash | `BAN` and `torn()`, `burner()`, `stack()` and `ASH` in `bps.py` | bass-pike-and-roe |
| Office roof at dusk | `film.py` | on-fire |
| Subway concourse, escalators, platform, train, go-kart | `world.py` | in-my-way |
| City pavement, corner shop, bin, traffic cone | `sets.py`, `street.py` | dry-eye-eel |
| Drains with money in them, candy shop | `props.py` | gummy-money |
| Crab family kitchen, back room full of gummies | `sets.py` | gummy-hoard |
| Closed burger restaurant kitchen | `sets.py`, `cfroom.py` | burger-crash |
| Pond in the park at sunset | `park.py` | goose-toothpaste |
| Cinema lobby with box office | `lobby.py` | one-seat |
| Medieval street, throne room | `town.py` | force-of-habit |
| Cave, stone eel mountain, Finley family dining room | `cave.py`, `home.py` | eel-cave |
| Wanted posters that burn from the middle, town notice board, staple gun, milk carton | `posters.py` | wanted |
| Eye doctor's: front desk, waiting chairs, eye chart, glass street door; a carpet that unrolls, spilled beans, eye drops | `clinic.py` | blind-spot |
| Bureau of Forms: lobby, basement, marble steps | `kit/bureau.py` | final-form |
| Mr. Finley's apartment | `group1/flat.py` | final-form |
| Subway: street entrance, coin gate, platform with a tunnel mouth, train from inside and outside, tunnel, line map, handcuffs | `manga/source/film15/subway.py` | manga chapter 15 |

## Effects

| Effect | Code | Film |
|---|---|---|
| Anything turns to spaghetti | `spag.Spag` | second-opinion |
| Poof of smoke, person becomes animal | `props.Poof`, `animals.py` | omakase |
| Gunfire, bullets cut into sushi, knife trails, tornado | `fx.py` | omakase |
| Fire, smoke, water jets, steam, soot | `blaze.py` | job-security |
| Water jet and spray | `wfx.py` | well-well-well |
| Slime, tears, bubbles, floods | `slime.py` | business-meh |
| Sauce or cement poured over a person | `pancakeman.goo` | short-stack |
| Bites that stay bitten | `eaten.py`, `film.bitten` | nugget, rug-court |
| Bites out of a car, a knitted mask or a coat somebody is wearing | `law.eat()` | dennis-attorney-at-law |
| Slices of pastrami or pickle that hit the camera, a rag that wipes it, fluffy money out of a dryer | `ads2.sudsextras`, `ads2.pickle`, `ads2.fluffy` | suds-and-duds, first-national-bank |
| Silver lids that lift, a book on a grill with flames, a loan stamp | `ads2.cloche`, `ads2.ledger`, `ads2.grill`, `ads2.flames`, `ads2.stamp` | first-national-bank |
| Hot, cold, flat and giant ducks; coats on a rail | `ads2.ducks`, `ads2.rail` | garys-snacks, suds-and-duds |
| Honey that runs out of a beehive, a stack of pancakes, bees that settle on somebody, cobwebs between any three points | `v3.pancakes`, `v3.web`, `pour` and `beeson` in `v3.extras` | doreens-diner |
| Chez Bernard with its new board (SPAGHETTI is crossed out, HAM), a follow spot that can be steered, one noodle that gives up, noodles hanging over somebody's arms, a shoe in spaghetti | `place.build`, `place.board`, `place.follow`, `place.Noodle`, `place.drape` in [`now-with-ham`](films/now-with-ham/film/place.py) | now-with-ham |
| A wall of shoeboxes that bursts, one red shoe on anybody, a bow between two moving shoes, two curtains that open | `v3.shoebox`, `v3.one_shoe`, `v3.shop`, `laces` in `v3.extras` | sole-mates-shoes |
| A tracksuit shop with rails, a podium and a hole in the wall; fat jars of gummy bears, labelled; a zip that closes over the lens; an empty tracksuit that falls over a heap; gummy bears hoovered out of a jar; noodles slurped into a mouth | `trk.shop`, `trk.jar`, `trk.Zip`, `trk.Drape`, `stream` in `trk.extras`, `trk.Noodles` | tracksuit-suits |
| The same shop with its sign (DRY CLEAN ONLY, THIS MEANS YOU), a dry cleaner's rail under the ceiling and two flaps in the wall | `dco.sign`, `dco.track`, `world=dict(flap=, slot=)` | dry-clean-only |
| A garment bag with somebody in it, a hanger for a person, a $19 tag, a twenty, a snack bag and Cheetos, a drop, a puddle, muddy boot prints | `dco.garment_bag`, `dco.longhanger`, `dco.tag`, `dco.twenty`, `dco.snackbag`, `dco.cheeto`, `dco.drop`, `dco.puddle`, `dco.prints` | dry-clean-only |
| A candy shop with jars of gummy bears that arms steal one by one, a hole in the wall behind a poster that lifts, a name tag, a dollar, a counter full of gummy bears | `gum.shop`, `gum.jar`, `gum.poster`, `gum.Thief`, `gum.tag`, `gum.dollar`, `gum.heap` | gummy-bear-emporium |
| The same shop at night with a trap in it: a bird cage for a tall person that drops and has a door and a lock, a key that can be anywhere, a velvet cushion with one gummy bear, a fat jar that empties, a stool, a rope; and the black place where thought-up gummy bears live | `trap.py` | bear-trap |
| A yellow kitchen with a door with five bolts, curtains, a lamp and a fridge door that a strong breath can pull, and a sink that a man fits through; a jar of pickles, full, empty, or with a dollar in it; single pickles; a manhole with a lid that flies; a sink plug; an arm on its own | `pk.kitchen`, `pk.jar`, `pk.gherkin`, `pk.money`, `pk.bag`, `pk.manhole`, `pk.cover`, `plug` and `armonly` in `pk_acts.py` | a-regular-guy |
| A magnifying glass with a huge eye in it, a stamped case file, a handbag, a plinth with a rope | `v3.magnifier`, `v3.solved`, `v3.handbag`, `v3.lair` | melikoi-also-a-detective |
| Eye beams that bend and bounce | `mel.Beams` | served-cold |
| Flying chips, a sea of chips | `chips.py` | the-bowl |
| Rubble, dust, flying rugs, diamond hands | `fx.py` | rugnarok |
| Ghosts, beams, toaster packs | `gear.py` | ghost-toasters |
| Flying slices that stick to faces | `deli.py` | loose-change |
| Long carpet pulled along any path | `run.Runner` | no-standing |
| Explosions, debris, puffs | `food.py` | shell-company |
| Revolver loaded bullet by bullet | `noise.loading` | noise-complaint |
| Pink convertible with FARTY BOYS on the doors and a tuba for an exhaust. People stand in it and go where it goes | `party.put_car`, `party.seat` | farty-boys-promo |
| Police car with flashing lights | `noise.police` | noise-complaint; farty-boys, where `hop=` makes it bounce |
| Flip clock that also runs backwards | `noon.Flip` | lunch-ends-at-two |
| Anybody turned grey and hollow for a few minutes, wearing off when you like | `void.hollow()` | time-out |
| A round hole in the floor that people fall into and come up out of, like a lift | `void.hole()`, `void.fall()`, `void.lift()` | time-out |
| Food that comes loose from somebody's shoes, flies, lands on a slope and stays; cheese that snows on people | `skate.shed()`, `skate.Rain`, `props_.snow()`, `props_.sprinkle()` | cant-stop-the-magic |
| A wave of rats that follows somebody up and down a ramp, and into the sky; eyes in a drain, and then what they belong to | `props_.wave()`, `props_.comet()`, `props_.eyes()`, `props_.pour()` | cant-stop-the-magic |
| A cloud of dust that hangs and thins out | `props_.cloud()` | cant-stop-the-magic |
| Food that has been away for centuries: a chip as limp as a wet leaf that drips, moldy pastrami with fur, nutmeg in lumps | `extras.soggy()`, `extras.moldy()`, `extras.nutlump()` | time-out |
| A gramophone with a horn, a song in a jar with a lid, record sleeves with any title, notes that fly and bend, a HEARD stamp | `records.gramophone()`, `records.jar()`, `records.sleeve()`, `records.note()`, `records.stream()`; the stamp in `shots.py` | living-records |
| Disco light spots, candle, book, matchbooks, lighter, blowtorch, telephone | `sets2.py` | mood-lighting |
| Bowl of soup with steam, ketchup in mid air | `noon.bowl`, `noon.steam`, `noon.glob` | lunch-ends-at-two |
| Rugs yanked out from under somebody at full speed, a pile on the back seat, a pig sandwich | `town.yanked`, `town.slab`, `Load` in `film.py` | lunch-run |
| Nigiri on trays, in pyramids and in a boat; a whole salmon that flaps, droops and wraps round a face; car keys; a goat in a sports car | `bar.tray`, `bar.pyramid`, `bar.boat`, `bar.salmon`, `bar.car_keys`, `bar.goat_car` | hold-the-pastrami |
| Outfits for big and small people: dinner jacket, florals, overalls, evening gowns, raincoats, and a turtleneck that swells and pulls down | `wear.cyc`, `wear.wit` | how-do-i-look |
| Brass cash register with a flag, a receipt of any length, umbrellas that open, a shirt on a hanger, a shop mannequin | `shop.register`, `shop.receipt`, `shop.umbrella`, `shop.shirt`, `wear.dummy` | how-do-i-look |
| One enormous tear, and the flood that comes out of it | `shop.tear`, `shop.Flood` | how-do-i-look |
| Explosion, falling luggage and seats, a poof of smoke, a splash as big as a whale, quick to render | `air.boom`, `air.debris`, `air.poof`, `air.splash` | in-flight-meal |
| A poster that curls, comes off and falls; a boombox whose lights keep time, on the ground or on the Snail | `place.Poster`, `place.Boombox` | shrimp-dance |
| Offer card that stands up, FOR SALE and SOLD lamp, negotiator's name plate, the Zebra's house at table size, his front garden without the house | `wash.py` | off-the-table |
| Gold case of money, bundle of notes, fat gold pen, waiting ticket, clipboard and biro | `deal.py` | off-the-table |
| A spatula the size of a drawbridge; a garden breakfast table that gets nicer in five steps; water, spray and splash crowns | `mortgage.spatula`, `mortgage.table`, `mortgage.Water`, `mortgage.Spray`, `mortgage.Crown` | an-arm-and-a-leg |
| Things for a fight: a wallet on a handkerchief, a protein shaker, sauce that stays on clothes and skin, steam out of the ears, a glow of flames, a comet's tail, a shock wave, lightning, cracks in the ground, a tracksuit top torn in half | `fight.py` | mess-him-up |
| A hole in a wall in the shape of a frog; a dry cleaner's rail with coats in plastic bags, one of them with a frog in it | `fight.hole()`, `fight.cleaned()` | mess-him-up |
| A floor of clouds that somebody flies through | `fight.clouds()` | mess-him-up |
| A telephone at somebody's ear or in a hand like a microphone, with a cord that stretches across a room | `place.phone()`, `place.cord_between()` | please-hold |
| A birdcage for a person; donuts with bites out of them, and their box; a plant that turns into spaghetti | `place.cage()`, `place.snack()`, `place.donutbox()`, `plantgone` in `shots.py` | i-dont-know |
| Can of beans with zebra stripes, padlock that closes, with a price tag, can opener, paper bag big enough for a Zebra, rug with somebody under it, scanner gun, price gun | `market.can`, `market.padlock`, `market.padtag`, `market.opener`, `market.paperbag`, `market.ghost`, `cast3.scangun`, `cast3.pricegun` | not-beans |
| X-ray body with a cracking spine | `gear.py`, `film.py` | portable |
| Card trick running in the background | `scam.Scam` | duty-free |
| Fire, smoke and sparks painted over the pictures | `fx.py`, `burn.py` | burger-crash |
| Limp spaghetti that falls over things | `noodles.Noodles` | spaghetti-hands |
| Beans, one by one and as a flood | `bath.py`, `sim.py` | bean-can-woman |
| Heaps of gummy bears | `gummy.Gummies` | gummy-hoard |
| A person melted into a talking puddle | `puddle2.Puddle` | burger-crash |
| Striped toothpaste, in a curl and as a jet | `film.py` | goose-toothpaste |
| Explosions of whipped cream and fish | `film.py`, `props.py` | force-of-habit |
| Stone growing over a person | `cave.Stone` | eel-cave |

## Music, played by code

Each `mix.py`, or `audio.py` in the avatar films, plays its own tunes from scratch, so you can change the notes.

| Style | Film |
|---|---|
| Noir jazz quartet | al-dente, second-opinion, noise-complaint |
| Bar blues, spaghetti western | the-cut |
| Showdown western, made in code | lunch-ends-at-two |
| Very serious food show: koto, flute, strings and a polite bassoon, made in code | hold-the-pastrami |
| Runway strut with a four on the floor beat, vibraphone waltz, surf guitar for a snail, made in code | how-do-i-look |
| Airline muzak that carries on after the plane has gone, koto and taiko hero theme, made in code | in-flight-meal |
| Dance song with a call and an answer: a very cheap keyboard in a boombox, then a full band with drums, piano and brass, made in code | shrimp-dance |
| Smug boardroom jazz: walking bass, finger snaps, vibraphone and a trumpet with a plunger, and a very sad string section for the crying, made in code | off-the-table |
| Ukulele strut, slap bass and brass, and a slow waltz that gains an instrument each time the table does, made in code | an-arm-and-a-leg |
| A sunny local business jingle on a cheap ukulele and a toy box, which stops dead for five bolts, is breathed in, and goes down the drain, made in code | a-regular-guy |
| Boxing film orchestra that gets bigger with every hit and stops dead: strings, drums, brass, choir, made in code; Chopin on a piano | mess-him-up |
| 1980s power ballad: electric piano, pads, guitars, a gated snare, from an amplifier and then from everywhere, made in code | say-it-out-loud |
| Doo-wop: double bass, brushes, finger snaps, piano and saxophone, in the room or down a telephone, made in code | please-hold |
| A slow double bass strut with finger snaps and a clarinet, for somebody who has just walked out of jail, and steel bars that groan, made in code | i-dont-know |
| A slow waltz on a diner radio, one bar of lift music and a ding, a low organ for the shadow dimension, a very small music box for a secret love of pie, a steel drum after a holiday, made in code | time-out |
| Skate punk with a surf guitar that only he can hear properly: loud when we are with him, thin and far away when we are not; in slow motion it turns into a choir, made in code | cant-stop-the-magic |
| A small shop band: double bass, brushes, piano, vibraphone and a muted trumpet, in a song with four singing records, made in code | [living-records](music/living-records/) |
| Supermarket ceiling music, and the Zebra's own slap bass groove played over it, made in code | not-beans |
| Court orchestra and lobby organ | no-standing |
| Banjo, tuba and whistle | tandem, lunch-run |
| Bossa nova | loose-change |
| Surf rock | shell-company |
| Muzak, wrestling rock | return-window |
| Lounge swing, Blue Danube | duck-machine |
| Monster orchestra | rugnarok |
| Spooky funk | ghost-toasters |
| Fairground organ | the-bowl |
| Heist | on-my-break |
| 1980s strut | nobody-in-my-house |
| Galop chase | short-stack |
| Disco | business-is-good |
| Heroic march | job-security |
| Smug business jazz, weeping violin | business-meh |
| Sunny rag and piano | finger-food |
| Walking bass, Mr. Finley's tune | fish-businessman, on-fire, in-my-way, burger-crash; twice as fast in bass-pike-and-roe |
| Lute, recorder and drum | force-of-habit |
| Tired waltz, love theme, jingles, gnome chase | final-form |
