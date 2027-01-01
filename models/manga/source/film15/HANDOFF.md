# Chapter 15, TUNNEL VISION (Volume 3, chapter 3): hand-off

**State:** drawn again on December 31, 2026, to the third round of [Ken's notes](../../book-3/REVIEW-NOTES.md), and again on January 1, 2027, to his print review (items 1 to 7), 38 pages with the cover: [the rough PDF](../../tunnel-vision-chapter-15-rough.pdf). Finished at 300 dpi on January 1, 2027: the pages are in [`pages/tunnel-vision`](../../pages/tunnel-vision), the inked panels in [`print-art/chapter-15`](../../print-art/chapter-15).

The idea in the creator's words is in [VOLUME-3.md](../../VOLUME-3.md). What was added to it is at the top of [SCRIPT.md](SCRIPT.md).

## Files

- `subway.py`: the hall under the manhole with its ladder, booth, gate and signs (`gates(signs=)`; `'~~~~'` in a sign is a squiggle, and a sign has words only if the reader is meant to read them), the go-kart lane with its two big signs (`lane()`), a station that goes past (`passing()`), the platform with the tunnel mouth, the train from inside and outside, the tunnel, the map, the signs, handcuffs, a frog's tongue, the card table, the cut deck and the Boss's sword, a window of spaghetti, flames, and the ticket inspector (`inspector()`, new in this chapter).
- `scenes.py`: what stands where, with the card trick (`game()`) and the coat he leaves behind (`emptycoat()`; person `nocoat` in `film.py` is him without it). `panels.py`: pages, panels, cameras. `letters.py`: every word, sound and pair of eyes. `review.py`: the light PDF.
- `film.py` is chapter 13's. It also knows the frogs of chapter 14, whose chin it cuts, and gives them Lime's visor and Dart's blind eye with `../film14/frogid.py`. Copy that file into the workspace too.
- The street of pages 1 to 3 is chapter 13's `town.py`, with an open manhole in it. The firm is BASS, PIKE & ROE, as on its door in The Other Side and Dry Eye Eel. On the title page (page 3) the sign stands on the roof (`roof=1`), or he covers it.
- Ink rules: the `BOOK=='15'` lines in `../film/ink.py`. Red is Shrimp Detective, crime (the sack, the stolen wallet, the cash machine), pastrami, the frames of the go-kart signs, and Mr. Finley's fire. He wears his dark business suit and his kart is grey, as in chapter 13.

## Build it

1. Set up `~/w` for chapter 13, with [its steps](../film13/HANDOFF.md#build-it), then make `~/w/film15` the same way: a copy of `~/w/film`, the shared scripts from `../film/`, chapter 11's `park.py`, and this folder's files over it.
2. Set up `business-is-good` (frogs, burglars, Snail, loot) and `noise-complaint` (librarian, the man with the baguette, the officer) as well, and copy the modules that are missing from `film15` out of them.
   Take `house.py` from chapter 16, not the one of `noise-complaint`: the empty coat on page 15 is its `stand()`.
3. `~/w/av13/fin.blend` and `.json` are Mr. Finley from `film13/avatars/bake_fin.py`.
4. Roughs: `SC=.4 W=4 N=1 bash film15/render.sh 7a 7b`, then `SC=.4 python film15/page.py`, then `mkdir -p /tmp/pdf; PYTHONPATH=film15 python film15/review.py OUT.pdf SCRIPT.md`. `PYTHONPATH=film15 python film15/panels.py` prints the panels.

## Good to know

- **The train runs along X and we look towards +Y.** Its floor and the platform are z 0; people in the tunnel stand at `TZ`, -0.62.
- **A reflection** is a real mirrored copy of him behind the window: `inside(..., refl=1)` with `hole=` for the window whose black pane has to go. The copy is person `r`, so a camera can go round its face. Windows are counted from the left; 4 is the one left of the middle.
- `rim=('b0','s')` in a panel gives those people a white edge, which black clothes need in a black tunnel.
- The long seat is `seat2`.
- The window he shot (page 23) has one round hole with a rim of spaghetti in every picture after it: `hit()` from inside, `outhole()` from outside. The heap of the inspector keeps the **black cap** and the Cyclops his **white cane**: chapter 16 shows both heaps on its page 3.
- `book-3/build/book_panels.py` uses `walk`, `bag`, `cane`, `sack` and the flames of this folder. Render `welcome` and `husband` once after a change to them.
- `KEY` in `panels.py` is a lamp for close-ups at the end of the platform, where he is otherwise in the dark.
- The five passengers sit where `SEATS` in `scenes.py` puts them: `five(off=)` leaves out the ones who are up. He never smiles.
- His gun is the shared seven-shot one, `../film/revolver.py`.
- In `H()` and `wh()` the direction of a hand and its palm follow the body (out, forward, up); only the place in `wh()` is in the world.
- `inside()` in `../film/page.py` keeps every balloon, caption and sound of this chapter within its own panel. `flash(stop=)` ends the line of a shot at what it hits.
- He fires seven times: once at the manhole (a miss, the line goes over Mr. Finley), four at his reflection, once at the inspector, and once where we only hear it. The tally in `book-3/build/pages.py` counts them.
- The coat joke (pages 13 to 16) needs its four pages: Shh, more stealing, more pastrami, the coat comes off and stays on the floor. Ken asked for it not to be squeezed again.
- `NOS_()` and `munch()` in `panels.py` are the close-ups of the five who say No (page 25).
- Page numbers start at `FIRST['15']` in `trim.py`.
- His coat is white and his hat grey, as in every other chapter. Both are rules for `BOOK=='15'` in `ink.py`.
