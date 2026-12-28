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
| Detective Shrimp | `shrimp.shrimp()`, revolver `shrimp.revolver()` | second-opinion |
| Salandra, his wife | `opinion.salandra()`; as noodles, `home.Wife` | second-opinion |
| Melikoi, the blue shrimp | `mel.melikoi()`, eye beams `mel.Beams` | second-opinion |
| Dennis the moth lawyer | `moth.dennis()`, wings `moth.Wings` | second-opinion |
| Judge Berber, the Prosecutor | `gown.judge()`, `gown.prosecutor()` | second-opinion |
| Moray Eel, Chief Eel | `eel.eel()` | second-opinion |
| Yakuza Frogs | `frogs.frog('boss')`, also `'deal'`, `'big'`, `'small'` | business-meh |
| The Snail | `snail.Snail`, what he steals `loot.py` | business-is-good |
| The Zebra | `zebra.zebra()`, cane `zebra.cane()` | business-is-good |
| Nana, Todd | `nana.nana()`, `nana.todd()` | business-meh |
| Blind Cyclops | `cyclops.cyclops()` | second-opinion |
| Daniel | `cast.json`, built by `character.Human` | mane-street |
| Unicorn | `unicorn.py`, mesh in `assets/shared/unicorn.npz` | mane-street |

## One film so far

| Character | Code | Copy from |
|---|---|---|
| Business Meh, the giant hairless cat | `cat.meh()`, his slime `slime.py` | business-meh |
| Nug the nugget, Fry | `nug.Nug`, `nug.Fry` | nugget |
| The seagull | `gull.Gull` | nugget |
| Dylan and Brenda, restaurant crew | `staff.dylan()`, `staff.brenda()` | nugget |
| Pancake Man | `pancakeman.py`, class `Stack` | short-stack |
| Gold Suit Man, who comes apart | `man.man()`, `man.split()` | business-is-good |
| Fire Chief, Brenda, Kevin | `crew.chief()`, `crew.brenda()`, `crew.kevin()` | job-security |
| Spaghetti Hands | `paws.man()`, hands `paws.Paw` | finger-food |
| Eye Witness | `ew.witness()` | second-opinion |
| Doctor, surgeon, psychiatrist, rocket scientist, hot dog vendor | `opinion.py` | second-opinion |
| Gary the vending machine | `gary.Gary` | duck-machine |
| Denise and the ducks | `ducks.Denise`, `ducks.Duck` | duck-machine |
| Haunted Blender | `haunt.Haunt` | return-window |
| Haunted toaster, fridge, washer, stove, microwave, kettle | `kitchen.py` | ghost-toasters |
| The Gamer, the kicker | `cast.gamer()`, `cast.kicker()` | second-opinion |
| Taco Shoes Guy | `troupe.py`, shoes `food.taco` | shell-company |
| Dot, Nelson, Kaylee | `crowd.py` | loose-change |
| Granny, gym guy | `folk.granny()`, `folk.gymbro()` | second-opinion |
| Navy SEALs | `people.seal()` | omakase |
| FBI agents | `crew.py` | the-bowl |
| Businessman, foodie, trucker in the diner | `cust.py` | business-meh |
| Officers, guards, mall cop | `uniform.py` | business-meh |

## Animals

`assets/animals/` has painted meshes: bear, dachshund, duck, frog, goat, goose, llama, pig, raccoon, rooster, tortoise, and a seal. `animals.animal('goat')` loads one, `animals.soldier('goat')` gives it a helmet (tandem, omakase and the-bowl have the module). They have no walk cycle, so they turn, nod and hop. `ox.py` has an ox that walks, and `sea.py` in a-regular-day has koi and an octopus.

## Make a new person

`people.Person` takes a dictionary: age, sex, build, skin, hair, clothes. `kit/human/catalog.json` lists every body, skin, hairstyle and outfit. A new head goes on top of such a person: look at `frogs.py`, `eel.py`, `cat.py` or `shrimp.py`, which all do it the same way.
