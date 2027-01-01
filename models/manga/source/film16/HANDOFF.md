# CLEANING HOUSE: hand-off

The house husband chapter of Volume 3's closing arc. Chapter 16; it was called House Special before.

**Rough pages, drawn again to Ken's notes. Finished at 300 dpi on January 1, 2027: the pages are in [`pages/cleaning-house`](../../pages/cleaning-house), the inked panels in [`print-art/chapter-16`](../../print-art/chapter-16).**

## Ken's story, in his own words

> There's maybe a chapter where he tries to be a house husband, and he tries to clean up the house, except he'll bump into something and he'll shoot it and it turns into spaghetti. He's like, oh, so then he has to hide the spaghetti under the rug so that Salandra doesn't see. And then the big finale is that, oh man, Moray Eel, your boss, is coming over for dinner, you need to cook him something good. And Fish-Headed Businessman's son is playing in Shrimp Detective's backyard and knocks something over, and Shrimp Detective's trying to cook in the kitchen. He just reflexively shoots out the window and hits the kid, and then he looks back at his food, and Moray Eel's coming down the driveway, and he looks at his food, it's all burnt, and he looks at the spaghetti outside that's just fresh, and it's all steamy and looks great. And then it jumps to them, Salandra, Shrimp Detective, now Shrimp Husband, and the Moray Eel boss all sitting around the dinner table eating spaghetti, and Salandra's like, wait, isn't this Fish-Headed Businessman's kid? And the moray eel's like, we don't talk about it.

## Done

- [SCRIPT.md](SCRIPT.md): 32 pages with the cover, what is planted, and which lines are not Ken's.
- `house.py`: his living room, kitchen, yard and front path, and everything in them (rug with a lump, vase, vacuum cleaner, coat stand, dinner table, plates of spaghetti, ketchup, red apron). Later chapters use it too.
- `avatars/bake_kid.py`: Mr. Finley's son from Wanted as plain meshes, in eight poses.
- `scenes.py` (what stands where), `panels.py` (pages and cameras), `letters.py` (every word and sound), `film.py`, `review.py` (the light PDF), and the ink rules for `16` in `../film/ink.py`.

## Drawn again (December 31, 2026)

Every note for this chapter in [Ken's notes](../../book-3/REVIEW-NOTES.md) is done, the amendments too; [SCRIPT.md](SCRIPT.md) says what is on each page. What came new with them:

- `house.py`: `cookie()`, `jar(gun)`, `shards()`, `fly()`, `card()` (the recipe), `dent()` (the trash can), `pane()`, `cap()`, `drops()`, and `plate(..., n=)` for a small or a big portion.
- `scenes.py`: `bare` is Shrimp Detective in his good coat without hat and apron, `hatin()` puts the hat in his hand, `mirror()` and `reflect()` are the standing mirror, `room(jar=1)` has the cookie jar on the cabinet.
- `letters.py`: `sweaton()` puts sweat drops on a face. Keep them on it, not beside it (Ken).

## Round 2 (December 31, 2026)

All of Ken's round 2 notes are in. New with them: the boy's poses `climb`, `lower` and `walk` in `avatars/bake_kid.py` (bake again if `~/w/av16` is older), and `also=` on a balloon in `../film/page.py`: a second tail, for two people who say the same thing. The Chief on the rug walks with the clip `37_01`, which has to be in `~/w/cmu/data/037/`.

## Round 3 (January 1, 2027)

All of Ken's round 3 notes are in, at rough size. What came new with them:

- His gun is the shared one, `../film/revolver.py`, in either hand: `hand='Left'` in `film.py`. It is in his left hand on pages 12 and 13, because the right one holds the vacuum cleaner.
- `house.py` and `scenes.py`: `jar=1` is the cookie jar alone, `jar=2` and `jar=3` have the gun in it. The vase falls to the left, away from him.
- The dots in the striped wallpaper are half as dark as in round 2, on every page of the chapter.
- Page 9 lost the surprised panel, page 13 has four panels now, and page 26 lost the heap with the tie. 32 pages as before, four shots as before.

## Print review (January 1, 2027)

Items 8 to 13 of [Ken's print review](../../book-3/REVIEW-NOTES.md) are in, at rough size, on pages 10, 11, 19, 21, 25 and 26. 32 pages and four shots as before.

- Page 10: the gun goes into the jar in a close-up of his hand. `jarhand()` aims for the middle of the jar (`JB`). The jar there is turned so that its label faces the camera. His sweat drops went, because his face is not in the picture.
- Page 25: Salandra says "And you burnt the roast." from outside the picture, over the roast.
- Item 13 was already right here, on page 14. The line it means is in Shelf Life.

## How it is built

1. Build `~/w` as in [chapter 14](../film14/HANDOFF.md#how-it-is-built), but as `~/w/film16/`, with `park.py` from `film13`.
2. The boy: `setup_avatar_film.py wanted --to ~/av/wanted`, then run `avatars/bake_kid.py` (the setup stops at its voices without Kokoro; the boy bakes all the same) with `PYTHONPATH=film13/avatars`. It writes `~/w/av16/kid.blend`, which is not in the repository.
3. `cd ~/w; SC=.4 bash film16/render.sh 1a 1b` draws and inks roughs, `SC=.4 python film16/page.py 01` letters a page. Without `SC` it is full size.

## Rules of this chapter

- In the house he is on the left and what he shoots is on the right. In the kitchen and the yard he is on the right and the boy on the left.
- From page 5 to the last: no hat, and a plain red apron over the trench coat. On pages 1 to 4 he has no apron yet and his hat in his hand.
- `trim.FIRST['16']` is 109 for now. Change it when the chapters before it are settled. It must stay odd.
- His head and Salandra's are solid red with white lights, also in close-ups. That is `rhi` in `ink.py`, for chapters 16, 17 and 18.
