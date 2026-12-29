# Cranberry Hills ad pages (Shrimp Detective print book)

Three bonus pages of fake in-world ads for the collected edition. Each page holds several small local ads and has its own layout, built from the town's characters, shops and running jokes. Ken asked for finished, print-ready graphics to review, not wireframes.

Status (2026-12-29): **all three pages drawn** by `ads.py` (`python ads.py 138`, `176`, `257`) into `../pages/ad-PAGE.png`, and placed in the book build. The copy below is used as written, plus a few extra lines; all of it is draft for Ken to cut or change. Page 3 sits on book page 257.

## The three pages

| Page | Where | Book page (review copy, 264-page layout) | Side |
|---|---|---|---|
| 1 | after Angel Hair (ch. 4) | 138 | left (even) |
| 2 | after Served Cold (ch. 5) | 176 | left (even) |
| 3 | back extras | 257 | right (odd) |

Ken (2026-12-29): the ads are bonus pages, and any other leftover bonus page also gets filled with ads. So the build should take the book page number as an argument, so a page can move or a fourth can be added.

## Print setup (from `source/film/trim.py`, `printbook.py`, `page.py`)

- 7 x 10 in trim, KDP paperback, 300 dpi. File is **2138 x 3075 px** (7.125 x 10.25 in).
- Bleed (0.125 in = 37.5 px) on top, bottom and the **outside** edge only, never the spine side. Left (even) page: bleed on the left. Right (odd) page: bleed on the right. `trim.cut(n)` gives the trimmed box.
- Keep lettering and page numbers 150 px in from every file edge (`trim.SAFE`). Thinnest line 3 px (0.75 pt).
- Page number: centred at `trim.NUM` = (PW/2, PH-169), Comic Neue Bold 34 px, ink. `bonus.py` shows how.
- Colours are exact: ink (9,9,9), paper (255,255,255), red spot (226,52,38). `printbook.py` quantises every page to those three and the blends between them, so draw only with them (greys = ink/paper mixes or halftone). Blue (24,98,222) belongs to Melikoi only (chapter 5); `printbook.py` would flatten it, so leave it out or ask Ken.
- Draw at 2x (`S=2`) and downscale with LANCZOS, like `page.py`.
- Save PNG with `dpi=(300,300)`, then bind with `img2pdf` at `trim.FILE_IN`.

## Look

Inked, halftoned 3D renders in black, white and red; black panel borders with white gutters (25 px); lettering from `source/fonts/`:

- Comic Neue Bold / Bold Italic: body copy, captions, balloons (`page.py` `Pg.text`, `Pg.caption`, `Pg.bubble`)
- Bangers: big headlines and sound effects (`Pg.sfx`: hand-cut, slightly crooked letters with an ink edge and paper halo)
- Dela Gothic One, Yuji Boku: Japanese sound effects and brush titles
- Also in the folder and good for ad headlines: Luckiest Guy, Rampart One, Reggae One, Comic Relief

`Pg` in `source/film/page.py` can be reused for the lettering so it matches the chapters exactly. It reads fonts from `~/w/fonts/`, so copy `source/fonts` there first. Red-and-white gingham (the chapter covers, e.g. `print-art/chapter-4/41a.png`) is the book's signature pattern and suits a pasta shop ad.

## Art to reuse (no rendering needed)

Inked pictures at twice page size are in `print-art/chapter-N/` (`XX.png`, cut-out masks in `XX_a.png` where they exist). Cut-outs from the cover are in `cover/art/` (shrimp with gun, spine Shrimp, spaghetti plates with meatballs, spaghetti clown, client, hydrant, moth, frog, car, stool).

Only use art from chapters in this book (1 to 6 and Fresh Pasta). Chapters 7 and 8 are the next volume, so keep their art out.

Useful panels:
- Ch. 4: `25b`, `26b` Dennis the moth lawyer; `32b`, `34b`, `37b` Eye Witness; `22b`, `22c` the client with the pearls; `5d` meatball on a plate; `41a` gingham title.
- Ch. 5: `15a` Melikoi's card ("MELIKOI. I DID IT."); `16b` his door ("ALSO A DETECTIVE"); `24c`, `33a` Melikoi with the $9.99 tag (blue, see colour note); `3c` the red hydrant.
- Ch. 6: `26c`, `26d`, `ven1` to `ven3` Hot Dog Vendor and cart; `dog1`, `dog2` hot dog; `6a`, `8b` the doctor; `17b` rocket scientist at the blackboard; `12b` meatball in the hospital bed; `23a` red-and-white parachute; `20a` rocket.
- Fresh Pasta: picture-day photographer panels (see `print-art/fresh-pasta/`).

## Ad ideas (from `wiki/wiki.json`, chapter scripts and film notes)

Draft copy, for Ken to cut or change. Each page: one big ad, three to five small ones, plus a tiny classified strip.

**Page 1, after Angel Hair: newspaper classifieds look** (columns, rules, a masthead like "THE CRANBERRY HILLS CLASSIFIEDS")
- Tony's Pizza: "We have an open kitchen. You can see everything." Eye Witness art. Small print: "Do not watch the kitchen. Face the window." (film I Saw That)
- Dennis, Attorney at Law: "Objection! ...Lamp." "Payment accepted in wool." Moth art.
- First National Bank: "We just do cheeseburgers now." Brenda: "Next."
- The Rug Exchange: "Persian down forty. Buy the dip." (Manhole Man)
- Mega Mart Returns: "Haunted? Return it. Have a nice day." (Todd)
- Lost and found: "Pearls. Not those ones. The other pearls."

**Page 2, after Served Cold: glossy magazine back-page grid** (bold boxed ads, coupons with dashed cut lines)
- MELIKOI, ALSO A DETECTIVE: "14 Brine Street, 2nd floor. I did it." (in-joke after the reveal)
- Dot's Laundromat: "The change machine is behind you."
- Gary's Vending: "It's ducks. It's always been ducks."
- Bureau of Forms: "Form 9 due by five. Window two, basement. Follow the beans." 
- Cranberry Hills Fire Department: "We started it. We put it out. At least we're doing a job."
- Coupon: "Spaghetti Hands 2, now showing. Twelve dollars a llama."

**Page 3, back extras: street posters and flyers stuck on a wall** (overlapping paper, tape, torn edges)
- Hot Dog Vendor's cart: "It's not rocket science. It's just spaghetti." Mustard and one twist of the tongs.
- Best Doctor in the City: "Three to four days. In the fridge."
- The diner (Doreen): "Lunch ends at two. Soup is ready at two."
- Hotel matchbooks: "$400. For the ambiance." (Fat Rat)
- Sushi Man omakase: "A regular day. Sushi man." Small print: "Not responsible for becoming an ox."
- Picture day, Fresh Pasta's photographer: "Look at the camera."

## How to build (plan)

1. `pip install numpy pillow opencv-python-headless img2pdf`; copy `source/fonts` to `~/w/fonts/`.
2. Write `ads.py PAGE OUT.png` here: a blank 2138 x 3075 sheet at 2x, the layout for that page, art pasted from `print-art/` (mask with `_a.png`, or threshold the panel's own white), lettering through `Pg`, page number at `trim.NUM`, downscale and save.
3. Check side-correct bleed (`trim.cut`) and that no text is within 150 px of an edge.
4. Bind all three with `img2pdf` for review; drop the PNGs into the book build.

Output for review was planned at `/mnt/project-files/shrimp-detective-ads/` (PNGs and one PDF). Nothing goes into the book until Ken approves the pages.
