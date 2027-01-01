# Chapter 23, A FORM OF SHRIMP: hand-off

The fifth chapter of Volume 4. Rough pages of the first version, 32 with the cover. Nothing is rendered at 300 dpi: that waits until Ken asks.

## Files

- [SCRIPT.md](SCRIPT.md): page by page, what is planted, and what is not from Ken.
- `form23.py`: `form(M, top)` is the form with as much of it as is left (`top` 4.4 is a whole sheet), `strip()` the last box. `office((hour, minute))` is Mr. Finley's room, with the clock. `ashes()`, `lampbent()`, `phone()`, `callcard()`, and `brine()` the house at 14 Brine Street.
- `scenes.py`: what stands where. It starts from chapter 22's. `talk23()` is the two of them at the desk (`side` -1 is the left end, 1 the right end, `top` how much of the form is left), `formup()` the form from above.
- `panels.py` (pages and cameras), `letters.py` (words, sounds and what he writes: `wr()`), `review.py` (the light PDF), `sheet23.py` (pages side by side, for checking).

## How it is built

1. Make chapter 22's workspace, `~/w/film22`, by [its hand-off](../film22/HANDOFF.md#how-it-is-built).
2. `sh setup.sh` in this folder makes `~/w/film23`. Run it again after every change here. It takes `town.py` from chapter 13, which has the building of Bass, Pike & Roe.
3. `SC=.4 W=4 N=2 sh ~/w/film23/render.sh 1a 2a` draws and inks roughs, `SC=.4 .venv/bin/python film23/page.py 01` letters a page. All 70 panels take about six minutes on four cores.
4. `cd ~/w/film23; ../.venv/bin/python review.py OUT.pdf SCRIPT.md`

Its ink rules are chapter 18's, with blue for Melikoi and his card. Its first page is book page 151 (`FIRST` in `trim.py`).

## Good to know

- **The form only gets shorter.** Keep `top` going down from page to page, and the clock going up.
- **Page 6 uses scenes of chapter 21.** A change to those jobs shows here too.
- **A telephone** goes to the ear on the far side of the face. On the near side it covers the eyes.
- New noises: FWOOF, FWOOOM, WHUMP. They need their lines if the volume gets a page of noises.
