# Chapter 9, MARKET PRICE: hand-off

**Print size done December 30, 2026, on Ken's word:** the finished pages are in `../../pages/`, the inked pictures in `../../print-art/chapter-9/`. Needs the voice lines (`c9/vo`) in the workspace, or everybody who talks has a closed mouth.

**Approved on December 29, 2026: all 36 pages and every line, as in [the rough PDF](../../market-price-chapter-9-rough.pdf).**

After that approval Ken asked for one change, an officer's face (last note below), and then called the chapter perfect.

## Done

- The story is the finished film's ([market-price](../../../films/market-price/)): a cover and 35 pages, 89 panels.
- `panels.py` (pages, panels, cameras), `letters.py` (every word, sound and drawn effect), `film.py`, `hunt.py`, `market.py`, `turns.py`, and the ink rules for chapter 9 in `../film/ink.py`. How to set it up, and what is special about it, is under Chapter 9 in [COMIC-README.md](../film/COMIC-README.md).
- Rough pages of the whole chapter, checked against the list in PANEL-GUIDE.md, then redrawn from Ken's notes.

## Ken's notes on the first rough pages, all done

- The spaghetti line on the price chart is blue. Blue can be used as a second colour when a picture needs one.
- The drummer has to look really scared when he says "Nobody's ever asked me that."
- The two burglars beside Shrimp on the first page must not look merged together.
- The gun at the microphone is a close, angled shot, with the microphone clear against the background.
- Buildings get a lighter halftone, and nobody's skin has the same dots as the building behind.
- The darker-skinned officer's features have to be clear on every page she is on (108, 110, 111). `face` in `panels.py`. The other officer's face on 124 is drawn the same way.

## Next, when Ken asks for it and not before

Full size: `cd ~/w; bash film9/render.sh $(python film9/panels.py)`, `bash film9/inkall.sh $(python film9/panels.py)`, then `python film9/page.py`. Look at every page, run `preflight.py`, and bind it with `screenbook.py`. Put the inked pictures in `print-art/chapter-9/` and tell the Volume 2 book thread. The chapter starts on page 91 of Volume 2.
