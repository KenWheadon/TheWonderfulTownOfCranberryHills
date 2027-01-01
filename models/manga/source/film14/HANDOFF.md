# Chapter 14, SHELL GAME: hand-off

The second chapter of Volume 3.

**Rough pages, fourth version: redrawn to all three rounds of Ken's notes of December 31, 2026 ([REVIEW-NOTES.md](../../book-3/REVIEW-NOTES.md)). Finished at 300 dpi on January 1, 2027: the pages are in [`pages/shell-game`](../../pages/shell-game), the inked panels in [`print-art/chapter-14`](../../print-art/chapter-14).**

## Ken's story, in his own words

> Next chapter in volume 3 should be basically the Yakuza frogs. They basically are like, oh my god, we gotta take this guy out, or at least steal his ammo. And like, oh my god, then we can turn people into spaghetti. And they dream about all these scenarios where they're turning people into spaghetti. And then finally at the end of the chapter, they steal the bullets and they get in a face-off with Detective Shrimp Detective. But turns out it's not actually the bullets that are magical. Turn people to shrimp. Turn people to spaghetti. No. It's actually Shrimp Detective's gun. And Shrimp Detective turns them all to spaghetti once again.

## Done

- [SCRIPT.md](SCRIPT.md): 34 pages with the cover, page by page, what is planted, and which lines are not Ken's.
- `loot.py` (the red bullets, the frogs' black revolver, the permit, a box of shop bullets, the giant fork, naan, the calendar, forks, napkins, loose caps and hats), `scenes.py` (what stands where), `frogid.py` (what tells the frogs apart), `panels.py` (pages, panels, cameras), `letters.py` (every word and sound), `film.py`, `review.py` (the light PDF), and the ink rules for `14` in `../film/ink.py`.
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
- `trim.FIRST['14']` is 37 for now: chapter 13 has 32 pages and starts at 5. Change it when chapter 13 is settled. It must stay odd.
- **The frogs:** Lime is the dealer and always wears a visor, a black band with a white bill. Dart is the small one, with a lighter grey suit, a very large pupil in the eye that sees, one blind white eye without a pupil, and a flat, straight scar right below it that is part of the head (`frogid.scar`), no stitches. Rock Salt is the big one and says "Rivet", never "Ribbit": Ken wants it that way. The Boss is the Boss. `frogid.mark(h, kind)`, straight after `frogs.frog(kind)`, puts the visor, the blind eye and the scar on; the ink rules are under book 14 in `../film/ink.py`.
- **Shrimp Detective only ever shoots bullets.** The frogs' bullets, the ones they stole and the ones from the shop, only go plink on him.
- Rock Salt's dream grows: four panels of `beat`, up to the giant fork in `feast`.
- The Boss's big spaghetti page (31) is the scene `grand`, made with `loot.glory`.
- On a panel with `ground`, only the people, the gun and what `fgx` names are cut out. Name a new prop there, or it disappears from the lettered page although the drawing shows it.
- `flip=1` on a panel mirrors the drawing before it is lettered. The office panels use it, so that the desk stays on one side.
- A panel's id starts with its page number (`17a` is on page 17), because the sound guide of the book reads its page numbers from there.
- `furniture.py` builds close copies of the ten Poly Haven things that show on pages 14, 17 and 18 of the chapter (book pages 50, 53 and 54): armchair, desk, shelf with drawers, desk lamp, covered car, hydrants, street lamp, bins, bench and plant. The finished pages are drawn with them, because Poly Haven was out of reach. With the real models in `dl/`, render panels 13b, 13c, 16a, 17a and 17c again and nothing else changes.
