# Shrimp Detective — Volume 3 character sheets

One sheet per recurring Volume 3 character (cases 13–18: Smoking Gun, Shell Game,
Tunnel Vision, Cleaning House, Shelf Life, House Arrest). Read this with
[PANEL-GUIDE.md](PANEL-GUIDE.md) before planning or redrawing a chapter, and
check a redraw against it the way the panel guide's regression checklist says:
every identifier below is attached to the model, not positioned per panel.

Compiled 2026-12-31 from `models/CHARACTERS.md`, `models/VOICES.md`,
`wiki/wiki.json`, `models/manga/PANEL-GUIDE.md`,
`models/manga/book-3/REVIEW-NOTES.md`, and the creator's round 2 and round 3
review notes. Anything not confirmed by those sources is marked
**unverified** — do not treat it as canon, and do not invent lore to fill it.

## Rules that apply to everybody

- **Identifiers live on the model.** A scar, visor, hat, or tie that is placed
  independently in each panel drifts and reads as an error. If a character
  below has a mark, it is in the same place, same shape, every panel,
  front-on included.
- **No duplicate models in a group.** Five passengers are five distinct
  characters. If two figures in a lineup could be swapped without anyone
  noticing, one of them is wrong.
- **Anatomy inside a gag stays connected.** Pupils visible in a slurp, claws
  attached to their spaghetti, hands that are hands (thumbs on the correct
  sides, never blobs), a bottle right way up with a drip that makes sense.
- **Character-truth vetoes outrank staging.** The "never" lines below are
  hard rules, not preferences: Shrimp does not smile broadly, the Cyclops
  always spews pastrami, Rock Salt never says "Ribbit."
- **Spaghetti transformation** starts where the bullet hits and spreads from
  there, with a half-and-half stage. A shot's red line stops at what it hits.
- **The revolver** follows its reference: cylinder swings out attached on its
  central axis, seven chambers, seven bullets everywhere in the book.
  Reloads happen off-panel unless the reload itself matters. Another
  character's gun looks like a different gun.
- **Dialogue commits.** Definite lines over questioning ones, filler removed,
  group lines said by the whole group with bodies in frame.

---

## Shrimp Detective

- **Role:** Protagonist. Solves every crime by shooting the suspect with a
  revolver that turns them into spaghetti. Volume 3 arc: hangs up his hat,
  becomes a house husband, learns a small percentage of those he shoots
  aren't guilty, ends as both husband and detective.
- **Model / look:** Shrimp head with long feelers/antennae, human body in a
  trench coat and fedora. Code: `shrimp.shrimp()`, revolver
  `shrimp.revolver()` (copy from second-opinion). Name is Shrimp Detective,
  never the other way round; Shrimp for short.
- **Identifiers:** Feelers, fedora, trench coat. He owns **many trench
  coats** — take one off and another is immediately underneath. At home in
  Volume 3: red apron (`house.py`, `lot.apron()`), hat on the rack, coat
  joining it a beat later.
- **Proportions / scale:** Adult human scale. Exact height relative to cast
  unverified; keep consistent with Salandra and the Chief in two-shots.
- **Signature props:** Seven-bullet revolver (the gun itself is magic, half
  off at a yard sale; ordinary store-bought bullets work — he must never
  shoot anything *from* the gun, per bullet-tree continuity). Cookie jar
  where the gun lives at home. Grocery list, shopping cart.
- **Expression range:** Dry, deadpan, tired. Reaction shot is a classic —
  still face, eyes doing the work. Sweating close-up when caught (mirrored
  against the Chief at dinner). **Never** a broad smile — a wide grin was
  cut in round 3 as something he would never do. Small, private softness
  with Salandra is allowed; grinning at the reader is not. Never looks at
  the camera for a punchline.
- **Voice:** Hard-boiled voiceover, dry and tired, short sentences. Definite
  declarations of law: "Family cannibalism is a crime." "Interrupting me
  while I'm on the case is *now* a crime." Counts his bullets out loud when
  it matters: "These are my last seven." Catchphrase: "Case closed."
- **Relationships:** Wife Salandra. Boss: Moray Eel chief. Neighbour: Mr.
  Finley (and his kid). Recurring suspects: the Yakuza Frogs, Mr. Finley.

## Salandra

- **Role:** Shrimp's wife; co-protagonist of the back half of Volume 3. The
  voice of law in the house ("Seven-year-olds are allowed to loiter"), then
  the one who kidnaps his boss and finally hands him the gun: "You know what
  to do."
- **Model / look:** Small red hat, a flower, pearls. Code:
  `opinion.salandra()` (second-opinion); as noodles, `home.Wife`. Spelling
  is Salandra (captions have heard Celandra/Candra — wrong).
- **Identifiers:** Red hat, flower, pearls, in every appearance. Named on
  the page a couple of times in the book — she is a person, not "the wife"
  as a label.
- **Proportions / scale:** Adult; exact relative height unverified.
- **Signature props:** Grocery/dinner list, the house rules. Gun handoff:
  barrel facing away from her, tilting down — never pointing at herself.
- **Expression range:** Deadpan warmth. Full-width face for "But isn't
  everyone guilty of something?" Close-ups carry her beats; text below her,
  not cutting her off. **Never** a bystander in her own scenes — she acts:
  sets the don't-shoot rule, kidnaps the boss, redefines the C word
  ("No. Cookies.").
- **Voice:** Plain, final. "It's just groceries." "Just don't shoot
  anything." "We don't say the C word in this house anymore."
- **Relationships:** Married to Shrimp. Kidnaps the Chief; hosts burglars at
  dinner without blinking.

## Mr. Finley

- **Role:** Fish-headed businessman, permanently on fire, commutes by
  go-kart through people in his way. Shrimp's neighbour; office at
  **Bass, Pike & Roe** (sign legible, never cropped to "BASS, PIKE").
- **Model / look:** Orange fish head, regular businessman suit (the striped
  tracksuit idea was reversed — businessman outfit everywhere), permanently
  on fire; it does not hurt, it is quite cozy. Manga mesh: `town.guest()`
  via `avatars/bake_fin.py` in `manga/source/film13`; avatar films:
  `cast.Fin`, head `fish.FishHead`, fire `burn.burning()`.
- **Identifiers:** Fish head + suit + flame + cigarette. Fire big enough to
  read behind other characters. Kart is **grey**, not red.
- **Proportions / scale:** Adult; seated low in the kart — centre him in his
  panel, not sunk at the bottom. Kart arcs upward out of doors, drifts with
  emphasis (SKRRRT placed so it never covers him).
- **Signature props:** Go-kart, cigarettes (a shot can take the cigarette
  out of his mouth — beam stops at the cigarette). Parking spot he defends:
  "You're in my spot."
- **Expression range:** Unbothered. "Ooh, they look delicious." "Woo!" going
  down a manhole. **Never** in pain from the fire, never tracksuit in the
  book.
- **Voice:** Cheerful obstruction. "You're in my way." "I kind of did"
  (set himself on fire). "No time to park. Gotta drive inside."
- **Relationships:** Wife and children (son is the kid in Cleaning House);
  neighbour to Shrimp and Salandra; extracted Dry Eye Eel from Tracksuit
  Crab in the films.

## Dry Eye Eel

- **Role:** Eel with very dry eyes; eyedrops are the payoff of Smoking Gun.
  One of the innocent-shooting pattern Shrimp reckons with.
- **Model / look:** Eel in a tracksuit. Manga mesh via `avatars/bake_eel.py`
  (`manga/source/film13`); avatar films `eel.Eel`. Not to be confused with
  Moray Eel, the chief/bank loan officer — different eel, different suit.
- **Identifiers:** Dry eyes, tracksuit, eyedrops bottle (labelled EYE DROPS,
  consistent size, right way up when dripping, drip and grip readable).
- **Proportions / scale:** Adult; spaghettification panel shaped to his
  body, not a horizontal strip; no BANG from the panel above cutting his
  head.
- **Signature props:** Eyedrops, pocket he reaches into (hand rendered
  clearly, emphasised, never a blob).
- **Expression range:** Alarmed certainty: "He has a gun!" — definite, not a
  question. Loves gummy bears (films).
- **Voice:** Dry, slow. Catchphrase in films: "Gummy bear."
- **Relationships:** Works at/visits Bass, Pike & Roe building in chapter 13
  (exact job unverified).

## The Yakuza Frogs (group rules)

- **Role:** Frog crime family. Their game: **cut a deck of cards with a
  sword, then take the wallet off the person's chest with the tongue.**
  Never a traditional shell game. Codes: `frogs.frog('boss'|'deal'|'big'|
  'small')` (business-meh); identifiers via `frogid.mark(h, kind)` in
  `manga/source/film14`. Their gun is a different style of revolver from
  Shrimp's — clearly a different gun (`loot.py` also holds their permit,
  red bullets, giant fork, naan, calendar).
- **Group staging:** All four in frame with bodies shown for group lines
  ("Oh my gosh." said by all four, bubble close to them). Nobody sliding
  out of the panel or cut off at the edge. Scared row: four faces, actually
  scared. Dreams are character: each frog's dream is how he would use the
  spaghetti power.

### Lime

- **Role:** The dealer, the planner ("His ammo. We take it.").
- **Identifiers:** **Visor, always** — redesigned so it reads as a visor
  front-on, not a flat disc or cap. Attached to the model.
- **Voice:** Bored dealer delivery. Dream is minimal: "This is a gun."
  "Okay." BANG. "That was the game. What a quick game."
- **Relationships:** Reports to the Boss; deck-cutter in the game.

### Rock Salt

- **Role:** The big one, the muscle. Last to try the gun on Shrimp.
- **Identifiers:** Biggest frog, buff. Sweating zoom after his dream.
- **Proportions:** Clearly larger than the other three; centred in his
  panels, dramatic pose held through BANG BANG and click click click —
  still aiming at Shrimp, never up at the ceiling. Plink bullets visibly
  hit Shrimp's forehead.
- **Voice:** Says **"Rivet"** — deliberate spelling, never "Ribbit."
  Dream: shoots the whole police department into a spaghetti pile.
  "Rivet..." (embarrassed, sweating).

### Dart

- **Role:** The small one. Basil line is his: he was spaghetti for a week.
- **Identifiers:** **One blind white eye, no pupil**, with a **plain flat
  scar straight down below the blind eye** — no stitch marks, not curved,
  attached to the model, consistent every panel. Seeing pupil drawn **much
  bigger** so the blind eye reads by contrast. Lighter grey suit. The blind
  eye first appears in Shell Game; its origin is unexplored and may be a
  future story — do not explain it. Propagate to cameos, neighbours pages,
  contents/line-up.
- **Proportions:** Smallest frog; middle position with talkers either side
  for the basil exchange.
- **Voice:** "I smelled like basil." Dream: border declaration, bread for
  dipping.

### Boss frog

- **Role:** Leader; polite menace. Passes the gun to Rock Salt: "You try,
  Rock Salt." Final spaghettification is the chapter's poster shot — big,
  spectacular, beautiful.
- **Identifiers:** Boss suit/eyelids (better eyelids in mess-him-up).
  Exact distinguishing marks beyond role unverified — keep him readable
  against the other three without inventing new marks.
- **Voice:** Very polite. "I'm listening." Dream is naan bread for Nan:
  "I love Nan" (committed, not "really like"). Double pun: naan/Nan.
- **Relationships:** Nan is his nan (per review notes). Commands Lime,
  Rock Salt, Dart.

## Cyclops (pastrami)

- **Role:** Enormous blind Cyclops; subway passenger in Tunnel Vision.
  Offers Shrimp pastrami to cheer him up; shot over a distribution licence.
- **Model / look:** Enormous, one eye, cane. Code: `cyclops.cyclops()`
  (second-opinion). In chapter 15 seated on the bench with the other four
  passengers; side-by-side with Shrimp, never stacked so Shrimp's head sits
  on her body (gender presentation in notes varies — **unverified**; follow
  the model as built).
- **Identifiers:** Single eye, cane, **pastrami and nutmeg spewing whenever
  speaking** — hands out catching it while "talking." Speech comes out as
  pastrami; actual words appear as text/subtitles and must be present —
  a panel where the reader can't tell what the Cyclops said is a defect.
- **Proportions:** Enormous relative to passengers; use the full page, no
  tiny figures in dead train-car space.
- **Expression range:** Very polite. **Never** says there is no pastrami or
  nutmeg — out of character; the spew never stops. Surprised face before
  the final BANG.
- **Voice:** Polite, generous. "Sorry you're having a bad day. Here, have
  something to cheer you up."
- **Relationships:** Fellow passenger; Nana once caught the pastrami speech
  in rye bread (films).

## Moray Eel, the Chief

- **Role:** Shrimp's boss. Puts him on leave (the deflation under the
  house-husband arc), comes to dinner, gets kidnapped by Salandra, enjoys
  it: "Take your time. These ropes are comfy."
- **Model / look:** Moray eel in a pinstripe suit. Code: `eel.eel()`
  (second-opinion). Same eel model family as the bank's Moray Eel loan
  officer — continuity desk item in the wiki; do not confuse with Dry Eye
  Eel (tracksuit).
- **Identifiers:** Eel head, suit, tie (the tie pull at dinner is Salandra's
  serving — the kid's tie; keep ties readable). Balancing arms walking over
  the lumpy rug he praises. Sweat close-up mirrored against Shrimp: Shrimp
  angled one way, Chief the other, sweat drops small.
- **Proportions:** Adult; at the dinner table he must not be swallowed by
  the table in close-ups.
- **Expression range:** Completely flat. Content tied up at dinner.
- **Voice:** Monotone, flat delivery. "700 crimes already, Shrimp. We've
  solved none. I could really use your help." "This is just a visit with a
  friend."
- **Relationships:** Boss to Shrimp; dinner guest/kidnap victim of Salandra;
  his police only dance against crime and patrol two blocks.

## Mr. Finley's kid

- **Role:** Seven-year-old neighbour kid; loitering suspect of Cleaning
  House; shot, served at dinner, tie pulled from Salandra's portion.
- **Model / look:** Child meshes in five poses: `house.kid()` via
  `avatars/bake_kid.py` (`manga/source/film16`). Fish-headed family —
  exact head design follows the baked model; do not redesign per panel.
- **Identifiers:** **Tie** (must be clearly visible when Salandra holds it
  up: "Is this our neighbor's kid?"), ball, fence-climb entrance (half-row
  climbing over, half-row lowering himself down).
- **Proportions:** Seven years old; small against fence, trash cans, window.
- **Expression range:** Cheerful criminal: "Crimes are fun." On being hit:
  "Spaghettied."
- **Voice:** Kid lines only; "Dad, I'm hungry" energy belongs to the crab
  kid in chapter 13, not him — do not cross the wires.
- **Relationships:** Son of Mr. Finley; neighbour to Shrimp and Salandra.
  Name unverified.

## Crab family (chapter 13)

- **Role:** Dad, mum, kid (and teen in films) — hungry family Shrimp shoots
  into spaghetti; dad eats kid; "We're all food."
- **Model / look:** `town.crab()` (manga chapter 13); avatar films
  `crab.Crab('dad'|'mum'|'teen'|'kid')`, Tracksuit Crab family.
- **Identifiers:** Crab claws **connected to their spaghetti** after
  transformation; pupils visible in slurps. Background crabs small but
  recognisable, never specks that read as dirt; foreground lineup clear.
- **Proportions:** Kid small beside dad; dad+kid zoomed faces for "We're
  all food," eyes looking over.
- **Voice:** Dad: "Well, I've got bad news. We don't got food." Kid: "What
  are we going to eat?"
- **Relationships:** Family unit; Finley watches them get eaten.

## Store manager (Extreme Big Market)

- **Role:** Chapter 17 engine: every gag, he appears, Shrimp pays in
  spaghetti added to the cart. "You know the drill."
- **Model / look:** Unnamed in sources — **name unverified**, do not invent
  one. Model reference: `shop.py` / `lot.py` in `manga/source/film17`
  (store, sign, tags). Keep the same model every appearance.
- **Identifiers:** Manager presentation consistent across ketchup, eggs,
  beans, spaghetti beats; pointing finger for the sign reveal (finger
  covers "EVEN IF IT WAS A CRIME," then lowers).
- **Expression range:** Weary procedure. Dot dot dot while pointing.
  Zoom on his face for "Either one."
- **Voice:** Retail flat. "Sir, you're going to have to pay for that."
  "Sir, the merchandise—" "We'll make it half off. Just go."
- **Relationships:** Employee of Extreme Big Market; nemesis-by-policy to
  Shrimp.

## Beans woman (Bean Can Woman)

- **Role:** Pops out of the giant bean-can display in chapter 17: "There are
  no beans." Shrimp: "That's all I needed to hear."
- **Model / look:** Lower half is a giant can of beans; often dripping
  beans and hiding the mess (films). Manga: `beanlady.beanlady()`
  (`manga/source/film17`); avatar films `cast2.Clerk`, `cast3.beanlady()`
  in can and shower cap. Name provisional in wiki.
- **Identifiers:** The can. Before the reveal she reads as a display; after,
  clearly a woman emerging — not a ghost or angel. Beans dripping is
  character, not mess to clean up.
- **Voice:** Confession, not warning. "There are no beans."
- **Relationships:** Works at / lives in the store display (exact status
  unverified).

## Cart-return guy and the cart man

Two different people; do not merge them.

- **Cart-return guy:** Extreme Big Market employee standing **beside the cart
  return in the opening shot**, windows on the wall behind so it reads as
  the same spot. Exchange: "What happens if I return it?" "There's a
  unicorn." "And if I don't?" "Then there isn't." Name/model unverified —
  keep consistent within the chapter.
- **The cart man:** Customer who returns his cart the whole way, little
  hands gesture, "one good man in this town," then wind moves the cart six
  inches and Shrimp shoots him. Security voice: "Sir, it's half a foot."
  Whether he is Daniel (who returned his cart in ep. 1 and got $100 from
  the unicorn) is **unverified** — do not label him Daniel without creator
  confirmation. Model reference: `lot.daniel()` exists in film17; check
  before assuming.

## Unicorn

- **Role:** Pays cart-returners; witness in House Arrest ("What did you
  see?" "Neigh." "Uh. So, nothing."); cries over the spaghetti pile at the
  end of Shelf Life, tears increasing, final panel is the tears — no extra
  page after.
- **Model / look:** `unicorn.py`, mesh `assets/shared/unicorn.npz`
  (mane-street); manga `lot.unicorn()` (film17). Gold hooves.
- **Identifiers:** Horn, gold hooves. Neigh panel: no tears muddying the
  joke, not in an awkward position. Witness framing: unicorn and Shrimp
  talking, "A witness" text along the bottom, EXTREME BIG MART title big.
- **Expression range:** Horse. Crying is allowed at chapter end; blank
  witness stare is the joke in chapter 18.
- **Voice:** "Neigh." Nothing else. Ever.
- **Relationships:** Employed by cart-return justice (mechanism unverified).

## Ticket inspector

- **Role:** Chapter 15 payoff: Shrimp never paid at the turnstile; inspector
  collects. Shot for interrupting.
- **Model / look:** Cap, dark uniform with **TICKETS** on it.
  `subway.inspector()` (`manga/source/film15`).
- **Identifiers:** Cap and TICKETS uniform; appears **behind** Shrimp for
  "Ticket, please." Spaghetti-except-the-head after the shot.
- **Voice:** Procedure. "Ticket, please." "That's a crime, sir." "That's
  only in the go-kart lane." Final word: "Sir?"
- **Relationships:** Transit authority; logic victim of the go-kart lane
  sign.

## The five passengers (Tunnel Vision)

Exactly five, distinct, seated on the bench — nobody hovering, nobody
duplicated. Same five standing outside earlier ("The same five passengers
who were standing outside"). Seating logic consistent with people behind
Shrimp when he shoots.

1. **Nanny / grandmother figure** — identity **unverified**: notes say
   nanny/grandmother; whether she is Nana (tiny grandma in wrestling gear,
   `nana.nana()`, purse, "Bingo night's CANCELLED!") is not confirmed.
   Do not duplicate her model; do not assume wrestling gear without
   confirmation.
2. **Pig** — presumably Pig Man (pig head, blue overalls over red checkered
   shirt, four legs in films; `folk.pig()`), wallet stolen by the frogs:
   "Hey, they stole my wallet!" Identity as Pig Man is likely but the
   four-legs detail in the manga is **unverified**.
3. **Bread guy** — man with bread; model/name **unverified**. He exists so
   the lineup is five distinct silhouettes. Do not give him a name or lore.
4. **Cyclops** — see sheet above.
5. **Cheeto Clown** — blue curly hair, white face paint, red/yellow
   polka-dot suit, never stops eating Cheetos, pulls bags from wig and
   collar (`oldcast.clown()`, second-opinion). Catchphrase: "They just
   keep getting PULLED!" Added to the lineup in round 3 to replace the
   duplicated grandmother.

## Deb, corner-store cashier

- **Role:** Chapter 18 cashier: $39.99, no pennies, "Sir, we don't do
  pennies anymore." Shrimp hands one $40 bill; awkward standing panel
  after her "Thanks."
- **Model / look:** `corner.deb()` (`manga/source/film18`); avatar films
  `props.deb()`, Deb at every counter. Keep the same Deb across counters.
- **Identifiers:** Behind the till; background shelves and signs do not
  compete with her line (no crooked no-refund sign).
- **Voice:** Flat retail. "That'll be $39.99." "Thanks."
- **Relationships:** Corner store; possibly the same Deb as every counter in
  town (films suggest so; manga confirmation unverified).

## Burglars

- **Role:** Rob the neighbours, then Shrimp and Salandra, repeatedly;
  invited to dinner; "They're just repurposing." "More people to share the
  food with."
- **Model / look:** Burglar close-up climbing through the window first,
  then full scene. Sack that says NOT MINE is the root-cause burglars
  (`hunt.burglar()`, `hunt.sack()`) — whether Volume 3 burglars carry it
  is **unverified**. Keep the same burglar models across weeks.
- **Expression range:** Domestic, unbothered at the table.
- **Voice:** Minimal; the joke is Salandra's hosting, not their lines.
- **Relationships:** Neighbourhood regulars by chapter 18's end.

## Police officers

- **Role:** Background law: Rock Salt's dream wipes out the whole
  department; in reality they only dance against crime — twerking, Farty
  Boys style — and patrol two blocks around their precinct.
- **Model / look:** `noise.hecop()`, `uniform.cop()` (noise-complaint);
  more officers `place.third()`, `place.big()` (please-hold). Dancing
  models exist in farty-boys. Twerking must read as twerking.
- **Voice:** Harmony/singing in films; in Volume 3 mostly visual.
- **Relationships:** Chief's department; Shrimp is the reason crime doesn't
  pile up outside their two blocks.

---

## Model reference index

Where the built models live, per `models/CHARACTERS.md`:

| Character | Code | Copy from |
|---|---|---|
| Shrimp Detective | `shrimp.shrimp()`, `shrimp.revolver()` | second-opinion |
| Salandra | `opinion.salandra()`; noodles `home.Wife` | second-opinion |
| Mr. Finley (manga) | `town.guest()`, `avatars/bake_fin.py` | manga/source/film13 |
| Dry Eye Eel (manga) | `avatars/bake_eel.py` | manga/source/film13 |
| Crab family | `town.crab()` | manga/source/film13 |
| Yakuza Frogs | `frogs.frog(...)`, `frogid.mark(...)` | business-meh; manga/source/film14 |
| Ticket inspector | `subway.inspector()` | manga/source/film15 |
| Finley's kid | `house.kid()`, `avatars/bake_kid.py` | manga/source/film16 |
| House/apron/props | `house.py` | manga/source/film16 |
| Store/cart/unicorn | `lot.py`, `shop.py` | manga/source/film17 |
| Beans woman | `beanlady.beanlady()` | manga/source/film17 |
| Deb / corner store | `corner.deb()`, `corner.py` | manga/source/film18 |
| Cookie jar, dinner, wind | `arrest.py`, `home18.room(...)` | manga/source/film18 |
| Cyclops | `cyclops.cyclops()` | second-opinion |
| Moray Eel / Chief | `eel.eel()` | second-opinion |
| Cheeto Clown | `oldcast.clown()` | second-opinion |
| Pig Man | `folk.pig()` | second-opinion |
| Nana (if nanny is Nana) | `nana.nana()` | business-meh |
| Unicorn | `unicorn.py`, `assets/shared/unicorn.npz` | mane-street |
| Police | `noise.hecop()`, `uniform.cop()` | noise-complaint |

Print-art and book pages for visual reference: `models/manga/book-3/pages/`
(contents, splash, tally, case pages) and `models/manga/book-3/print-art/`
(husband, welcome). No standalone model-view reference images were found in
the tree — the code above is the reference; render model views from it
rather than redrawing from memory.

## Known gaps (unverified — creator to confirm)

- Nanny passenger identity (Nana or not) and her outfit in the manga.
- Bread guy model and name; store manager name/model; cart-return guy
  model; whether the cart man is Daniel.
- Boss frog distinguishing marks beyond role; Pig Man's four legs in manga.
- Cyclops gender presentation; exact relative heights across the cast.
- Finley's kid's name; Deb-as-every-counter in the manga; burglars' sack.

## Round-3 character truths (creator, Dec 2026)

- **Shrimp** is "just a detective in an apron," never a gunner; he apologises to Salandra ("Sorry, Salandra. There are dishes that need to be done") rather than deflecting. "You just never know with a house this dirty."
- **Salandra** has agency in both directions: she stops him shooting groceries ("It's just groceries") and later hands him the gun ("You know what to do"). Her lines are plain and final.
- **The Chief's** verdict on Shrimp: "You're the reason this city can sleep."
