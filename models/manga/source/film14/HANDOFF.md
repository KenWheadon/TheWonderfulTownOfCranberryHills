# Chapter 14, SHELL GAME: hand-off

The second chapter of Volume 3.

**Rough pages, waiting for Ken's notes. The 300 dpi render is on hold: do not start it until Ken asks for it.**

## Ken's story, in his own words

> Next chapter in volume 3 should be basically the Yakuza frogs. They basically are like, oh my god, we gotta take this guy out, or at least steal his ammo. And like, oh my god, then we can turn people into spaghetti. And they dream about all these scenarios where they're turning people into spaghetti. And then finally at the end of the chapter, they steal the bullets and they get in a face-off with Detective Shrimp Detective. But turns out it's not actually the bullets that are magical. Turn people to shrimp. Turn people to spaghetti. No. It's actually Shrimp Detective's gun. And Shrimp Detective turns them all to spaghetti once again.

## Done

- [SCRIPT.md](SCRIPT.md): 42 pages with the cover, page by page, what is planted, and which lines are not Ken's.
- `loot.py` (the red bullets, the frogs' black revolver, the permit, the button, the chip, forks, napkins, loose caps and hats), `scenes.py` (what stands where), `panels.py` (pages, panels, cameras), `letters.py` (every word and sound), `film.py`, `review.py` (the light PDF), and the ink rules for `14` in `../film/ink.py`.
- Rough pages of the whole chapter, checked against the list in PANEL-GUIDE.md.

## How it is built

It stands on three films:

1. `setup_film.py the-cut --to ~/w`, `setup_film.py duty-free --to ~/w-df`, `setup_film.py noise-complaint --to ~/w-nc`, and copy the contents of `dl/`, `ext/` and `bvh/` of the last two into `~/w`.
2. Make `~/w/film14/`: everything from The Cut's film, then what is missing from Duty Free, then `shrimp.py`, `noir.py`, `bank.py`, `noise.py`, `rider.py` and `bike.py` from Noise Complaint, then what is still missing (`human/`, `lib/` and so on).
3. Lay the shared scripts from `source/film/` and this folder over it, and put `source/fonts/` at `~/w/fonts/`.
4. `cd ~/w; SC=.4 bash film14/render.sh 1a 1b` draws and inks roughs, `SC=.4 python film14/page.py 01` letters a page. Without `SC` it is full size.

## Rules of this chapter

- In a stand-off he is on the left and the frogs are on the right. In the frogs' dreams the frog is on the left.
- Dreams and the memory of The Cut are on black paper, everything else on white.
- The bullets are red. The frogs' gun is black with a white grip and his is nickel, so that nobody mixes them up.
- `trim.FIRST['14']` is 41 for now: chapter 13 has 36 pages and starts at 5. Change it when chapter 13 is settled. It must stay odd.
- The big one's dream grows: `beat(0..2)` draws one policeman, one heap and a hill on plain black, and page 14 is the mountain. `onebutton` is the button on its own, `gunshow('crust')` the gun with the bread on plain red.
