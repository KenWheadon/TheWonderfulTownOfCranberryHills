# Chapter 10, CRIME OF FASHION: hand-off

**Print size done December 30, 2026, on Ken's word:** the finished pages are in `../../pages/`, the inked pictures in `../../print-art/chapter-10/`.

A one-off after Market Price (chapter 9), before Joy Ride (chapter 11).

**Rough pages, approved by Ken on December 29, 2026.**

## Ken's story, in his own words

> The idea is he goes up against the fashion police. He's been finding there have been people who've been reporting someone's been harassing them about their clothing. He goes out and finds the fashion police, who actually were tracking him down because his trench coat is way 2 decades ago. And that's a fashion crime.

His notes on the first storyboard, all in: nobody buys bullets, because the bullet tree gives them again now that the noise has stopped. The woman is completely wrapped up in the tape. The barrel is really tiny and squeezes the man out of both ends. The man who was told "no" twice cries as if it were the most traumatic thing he has ever been through. On the second storyboard: "I love it", and straight to the graphic novel, without a film.

Not Ken's: the title, the three victims, the map where every string leads to ME, the bait who asks for his costume, Captain Couture and Officer Cuff, BEST BEFORE 2006, the coat under the coat, trench coats coming back into fashion, "Not the shoes", and the golden boots at the end.

His notes on the first roughs (December 29, 2026), all in: "Their feelings" on page 2; no face before the sandals; "No" on the three close-ups and no group picture before them; "But their shoes were incredible"; the bait's outfit in big close-ups on plain red and black, without the line about the worst dressed man; "I blended in and waited", "And it didn't take long"; "Oh, Friday too"; the page about the eleven victims is cut, because the Fashion Police need no deeper reason; "And that one, too" and coat after coat, each a year older, down to 1982; "If you won't take it off, we'll cut it off"; the radio's new fashion update, with all expiry tags null and void; "Do it! Just not the shoes."; the first man wears socks in his sandals, and you must see it, because that is the joke. The rules that follow from them are in [PANEL-GUIDE.md](../../PANEL-GUIDE.md#every-panel-earns-its-place).

"Cease to exist", which he dictated at "Do it!" (page 36), stays out: he was asked. The lines in `shots.py` are still the storyboard's; SCRIPT.md and `letters.py` are right.

## Done

- [SCRIPT.md](SCRIPT.md): 41 pages with the cover.
- [storyboard/](storyboard/): the approved storyboard, 43 shots.
- `fashion.py` (all the people, clothes and things), `shots.py` (the storyboard's scenes; `turned()` mirrors the street, so that Shrimp Detective is on the left), `film.py`, `panels.py` (82 panels), `letters.py`, `review.py` (the light PDF) and the `BOOK=='10'` rules in `../film/ink.py`.
- Rough pages of the whole chapter, checked against the list in PANEL-GUIDE.md.

## How it is built

1. `setup_film.py noise-complaint --to ~/w` makes the workspace. Copy its `film/` to `film10/`.
2. Lay the shared scripts from `source/film/` over it, then this folder. Put `source/fonts/` at `~/w/fonts/` and `ref/` at `~/w/ref/` (the pictures on Officer Cuff's sheet).
3. `cd ~/w; SC=.4 bash film10/render.sh 1a 1b` draws and inks roughs, `SC=.4 python film10/page.py 01` letters a page. Without `SC` it is full size. All 82 roughs take about ten minutes with three workers.
4. `python film10/review.py OUT.pdf film10/SCRIPT.md` makes the PDF for the phone.

## Rules of this chapter

- Sequins are drawn as rows of little scales, because metal has no colour of its own in the passes. Captain Couture's are black and white, Officer Cuff's are red dots: hot pink with one spot colour. `seq` in a panel sets their size.
- The boots stay whole when their owners turn into spaghetti: `shoeless()` in `panels.py`. No sound effect may cover them.
- `trim.FIRST['10']` is 127, with 41 pages, so that chapter 11 can stay where it is. An odd length keeps the advertisement after it in place.
