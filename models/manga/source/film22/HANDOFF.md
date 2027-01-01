# Chapter 22, FLIPPED: hand-off

The fourth chapter of Volume 4. Rough pages of the first version, 34 with the cover. Nothing is rendered at 300 dpi: that waits until Ken asks.

## Files

- [SCRIPT.md](SCRIPT.md): page by page, what is planted, and what is not from Ken.
- `grill22.py`: the burger place. `place()` is the building, `kitchen(n)` the inside with what he still owes on the wall, `grill()` and `row()` the hot plate and its patties, `patty(M, kind)` one of them (`raw`, `done`, `burnt`), `spatula(hand, tip)`, `papercap()`, `smoke()`, `window22()` the drive-through, `ten()` a ten-dollar bill.
- `film.py`: two new people, `cook` (he, with the paper hat on top of his hat) and `blue` (Melikoi, with the paper hat and his price tag).
- `scenes.py`: what stands where. It starts from chapter 21's. `plate()` is the grill with a few patties, `q_()` a question, `air()` patties in the air, `crab22()` the crab family at a size that fits at a counter.
- `panels.py` (pages and cameras), `letters.py` (words and sounds), `review.py` (the light PDF), `sheet22.py` (pages side by side, for checking).

## How it is built

1. Make chapter 21's workspace, `~/w/film21`, by [its hand-off](../film21/HANDOFF.md#how-it-is-built).
2. `sh setup.sh` in this folder makes `~/w/film22`. It also fetches the crab family from the film Gummy Hoard. Run it again after every change here.
3. `SC=.4 W=4 N=3 sh ~/w/film22/render.sh 1a 2a` draws and inks roughs, `SC=.4 .venv/bin/python film22/page.py 01` letters a page. All 65 panels take about six minutes on four cores.
4. `cd ~/w/film22; ../.venv/bin/python review.py OUT.pdf SCRIPT.md`

Its ink rules are chapter 18's, with blue for Melikoi. Its first page is book page 117 (`FIRST` in `trim.py`).

## Good to know

- **Blue is only the other cook**, always small and in the back. Chapter 24 needs the reader to have seen him.
- **Two shrimps in one picture** share one coat material (`samecoat()` in `film.py`), or the second one gets black sleeves.
- New noises: TSSS, FLOP, DING. They need their lines if the volume gets a page of noises.
