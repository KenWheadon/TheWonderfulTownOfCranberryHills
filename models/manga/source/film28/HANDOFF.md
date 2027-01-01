# Chapter 28, FAMILY BUSINESS: hand-off

The fourth chapter of Volume 5. Rough pages of the first version, 34 with the cover. Nothing is rendered at 300 dpi: that waits until Ken asks.

## Files

- [SCRIPT.md](SCRIPT.md): page by page, what is planted, and what is not from Ken.
- `biz28.py`: the sets and things. `hall()` the corridor, `doorwall()` one door with its sign, `counter()`, `now()` and `bench()` the register of companies, `press()` and `collar()` the steam room, `skel()` one member of the skeleton staff, `liquid()`, `closet()`, `book()` the register, `vault()`.
- `scenes.py`: what stands where. `F_()` is Mr. Finley in his kart, `CL()` the librarian.
- `panels.py`, `letters.py`, `review.py`, `sheet28.py`: as in the chapters before.

## How it is built

`sh setup.sh` makes `~/w/film28` from [chapter 27's workspace](../film27/HANDOFF.md#how-it-is-built). The commands are the same with 28 in them. Its first page is book page 109, and it ends on 142, so chapter 29 starts on 143.

**Mr. Finley needs `~/w/av13/`,** as in chapter 13. `setup_avatar_film.py in-my-way --to ~/av/in-my-way` copies the film and its models. It stops at the voices when there is no Kokoro, and that is fine here: write `{}` into `~/av/in-my-way/tts/lines.json`, install `soundfile`, and run `NOTEX= PYTHONPATH=film13/avatars python film13/avatars/bake_fin.py ~/w/av13` from `~/av/in-my-way`. It takes less than a minute.

## Good to know

- He sits behind his desk in his office (`FIN3()`, chapter 23). Everywhere else he has his kart.
- The walls and the ceiling of `hall()` cast no shadow, or his white coat goes black in there.
- `skel()` is one seated figure. `food=1` puts spaghetti where his stomach would be. Give `PK.pile()` a `floor=` when it lies on a table, or it ends up under it.
- Shrimp Detective wears his father's shoes in every scene: `S_()` puts them on.
