# Chapter 30, OLD NEWS: hand-off

The last chapter of Volume 5. Rough pages of the first version, 34 with the cover. Nothing is rendered at 300 dpi: that waits until Ken asks.

## Files

- [SCRIPT.md](SCRIPT.md): page by page, what is planted, and what is not from Ken.
- `film.py`: `robin`, the masked shrimp, who stands under the key `r`.
- `news30.py`: the masked shrimp, her room, her glasses (`wears()` puts them on her, `low=1` on the tip of her nose), the toaster, the toy gun and its flag, the newspapers, the roofs and the alley.
- `scenes.py`: what stands where. `attable()` is the talk at her table and takes everything that changes in it, `beams()` is the look from her eyes, `news(n)` a page of the old paper.
- `panels.py`, `letters.py`, `review.py`, `sheet30.py`: as in the chapters before.

## How it is built

`sh setup.sh` makes `~/w/film30` from [chapter 29's workspace](../film29/HANDOFF.md#how-it-is-built). The commands are the same with 30 in them. Its first page is book page 177, and it ends on 210, so Volume 5 has 206 story pages, 5 to 210.

## Good to know

- **A newspaper page is a scene with a sheet in front of it.** `sheet30()` has a hole where its photograph is, and whatever stands behind the hole is in the photograph. `small=(size, height)` shrinks the sheet round the hole, which brings the person in it closer (page 33).
- `mom()` has no glasses of her own. Anybody who uses her calls `wears()` after she stands or sits.
- **Nobody says whose father the masked shrimp is.** That is Volume 6: [OUTLINE.md](../../book-6/OUTLINE.md).
- Volume 5 has no front or back pages, cover or whole-book PDF yet.
