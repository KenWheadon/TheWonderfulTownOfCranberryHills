# Chapter 15, TUNNEL VISION (Volume 3, chapter 3): hand-off

**State:** script and rough pages sent on December 29, 2026: [the rough PDF](../../tunnel-vision-chapter-15-rough.pdf). Waiting for the creator's notes. Do not start the 300 dpi render until they ask for it.

The idea in the creator's words is in [VOLUME-3.md](../../VOLUME-3.md). What was added to it is at the top of [SCRIPT.md](SCRIPT.md).

## Files

- `subway.py`: the entrance, the gate, the platform with the tunnel mouth, the train from inside and outside, the tunnel, the map, the signs, handcuffs, a frog's tongue, a window of spaghetti, flames, and the ticket inspector (`inspector()`, new in this chapter).
- `scenes.py`: what stands where, with the crimes that go past the window. `panels.py`: pages, panels, cameras. `letters.py`: every word, sound and pair of eyes. `review.py`: the light PDF.
- `film.py` is chapter 13's. It also knows the frogs of chapter 14, whose chin it cuts.
- Ink rules: the `BOOK=='15'` lines in `../film/ink.py`. Red is Shrimp Detective, crime (the sack, a frog's tongue, the cash machine), pastrami, and Mr. Finley's fire. His suit is striped and his kart is grey, as in chapter 13.

## Build it

1. Set up `~/w` for chapter 13, with [its steps](../film13/HANDOFF.md#build-it), then make `~/w/film15` the same way: a copy of `~/w/film`, the shared scripts from `../film/`, chapter 11's `park.py`, and this folder's files over it.
2. Set up `business-is-good` (frogs, burglars, Snail, loot) and `noise-complaint` (librarian, the man with the baguette, the officer) as well, and copy the modules that are missing from `film15` out of them.
3. `~/w/av13/fin.blend` and `.json` are Mr. Finley from `film13/avatars/bake_fin.py`.
4. Roughs: `SC=.4 W=4 N=1 bash film15/render.sh 7a 7b`, then `SC=.4 python film15/page.py`, then `mkdir -p /tmp/pdf; PYTHONPATH=film15 python film15/review.py OUT.pdf SCRIPT.md`. `PYTHONPATH=film15 python film15/panels.py` prints the panels.

## Good to know

- **The train runs along X and we look towards +Y.** Its floor and the platform are z 0; people in the tunnel stand at `TZ`, -0.62.
- **A reflection** is a real mirrored copy of him behind the window: `inside(..., refl=1)` with `hole=` for the window whose black pane has to go. The copy is person `r`, so a camera can go round its face. Windows are counted from the left; 4 is the one left of the middle.
- `rim=('b0','s')` in a panel gives those people a white edge, which black clothes need in a black tunnel.
- The long seat is `seat2`. What a passenger has stolen on page 22 is missing from page 23 on, and is carried out on page 30: keep them the same.
- `KEY` in `panels.py` is a lamp for close-ups at the end of the platform, where he is otherwise in the dark.
- Page 21 is a black page without a picture. Everything on it is in `dark()` in `letters.py`.
- Page numbers start at 75 (`FIRST['15']` in `trim.py`) until Volume 3 has a page plan.
- His coat is white and his hat grey, as in every other chapter. Both are rules for `BOOK=='15'` in `ink.py`.
