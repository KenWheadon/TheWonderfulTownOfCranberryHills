# Chapter 29, COOKING THE BOOKS: hand-off

The fifth chapter of Volume 5. Rough pages of the first version, 34 with the cover. Nothing is rendered at 300 dpi: that waits until Ken asks.

## Files

- [SCRIPT.md](SCRIPT.md): page by page, what is planted, and what is not from Ken.
- `film.py`: the four frogs of Shell Game, by `boss`, `deal`, `big` and `small`, with the visor and the blind eye of `../film14/frogid.py`.
- `cook29.py`: the kitchen, the soup, every paper (`paper()` is a form with lines of your own), the frogs' door and their office, and the dark room the Boss remembers.
- `scenes.py`: what stands where. `FR()` is a frog on his feet, `frogsit()` one behind a desk, `boss()` the talk at the Boss's desk, `shape()` whoever stood in the door.
- `panels.py`, `letters.py`, `review.py`, `sheet29.py`: as in the chapters before.

## How it is built

`sh setup.sh` makes `~/w/film29` from [chapter 28's workspace](../film28/HANDOFF.md#how-it-is-built), and takes `frogs.py` and `folk.py` from the film Business Is Good. The commands are the same with 29 in them. Its first page is book page 143, and it ends on 176, so chapter 30 starts on 177.

## Good to know

- Each frog's suit has a material of its own (`outfit_toigo_male_SuitBoss`, `SuitLime`, `SuitRock`, `SuitDart`). With one name for all four, ink gave them the same tone.
- The ink rules for frogs' eyes and for Dart without spots hold for chapters 14, 15, 29 and 30 (`../film/ink.py`).
- **The shape in the door has no hat.** It is meant to look like his father at first, and is not: see chapter 30.
