# Chapter 12: hand-off

**Print size done December 30, 2026, on Ken's word:** the finished pages are in `../../pages/`, the inked pictures in `../../print-art/chapter-12/`.

The script and all 37 rough, lettered pages are drawn. **Approved on December 29, 2026: script, title, all pages and every line, as in [the rough PDF](../../bench-warrant-chapter-12-rough.pdf).**

## Ken's story, in his own words

> Then the chapter 12, I'm thinking it would be good to have another one-off. This one more just on the comedy side. Well, the last one was a little bit of like romantic. This one would be pure comedy. He should actually be in court because, you know, of all the people who's been turned into spaghetti, he has actually been brought to court. However, they can't charge him because all the benches are being turned into spaghetti. And the judge is like, well, clearly, it's you. And he's like, what do you mean? He's like, well, all the crimes that you're being accused of have you turning things into spaghetti. And then he's like, no, there's another guy that also turns things into spaghetti. The judge is like, oh yeah, really? It's like, yeah, I have an eyewitness. And he brings up eyewitness, and eyewitness is like, yes, it's a shrimp in a trench coat that turns things into spaghetti. And the judge is like, so you? And he's like, no. He's like, okay, well, where is this guy? He's like, we can't, why can't he go on the witness stand? And it's like, oh, well, I turned him into spaghetti.

## Done

- [SCRIPT.md](SCRIPT.md): every page and line as drawn.
- All the code for this chapter is in this folder. `court12.py` builds Pasta Court on top of `court.py`: benches as objects of their own (`pew1` to `pew5`, `jbench`), the heaps, the exhibits, the meatball jury, the list of charges, the warrant, the judge sitting without his bench. `poses.py` is `shots_court.py` of the film Noise Complaint. The rules for this chapter in the shared scripts are under `BOOK=='12'`.

- [`storyboard/`](storyboard/): the same pictures as a timed storyboard, 3:22, with rough Kokoro voices, for judging the pace. `board.py` is the list of shots, lines and pauses, `rec.py` records the lines, `make.py` puts the video together from `~/w/rough12` and `~/w/bw/vo`.

## Draw it again

1. `python models/tools/setup_film.py noise-complaint --to ~/w`, plus `pip install bpy opencv-python-headless scikit-image OpenEXR img2pdf pypdf` and the system package `libtbb12`. Poly Haven must be reachable.
2. Copy `~/w/film` to `~/w/film12`, copy or link the shared scripts from `source/film/` into it, then copy this folder over it. Copy `source/fonts` to `~/w/fonts`.
3. Rough: `bash film12/rough.sh OUT.jpg 1a 1b ..`, then `SC=.4 python film12/page.py`, then `python film12/review.py OUT.pdf SCRIPT.md` for the light PDF. Full size: `render.sh`, `inkall.sh` and `page.py` without `SC`.

## When Ken asks for the 300 dpi render

Full-size render, pages into `models/manga/pages/bench-warrant/`, the reading copy, print art, and the pages for Volume 2 (this chapter starts on book page 207 there).

## The brief this was made to

- **Ken sees the script and rough pages before the full-size inked render.** One report: the script, and rough low-resolution lettered pages of the whole chapter as one light PDF for his phone, not two copies. Do not start the full render until he says the roughs are good.
- Run the rough-page checklist in [PANEL-GUIDE.md](../../PANEL-GUIDE.md) first and fix what fails.
- Keep his beats, their order and the last line. Fill in only what they need. The other guy is Melikoi.
- A real setup and an actual funny joke. Literal, deadpan logic; payoffs that call back to something planted; his own defense makes things worse step by step; the last line is the biggest. The reader sees why each bench turns.
- The name is Shrimp Detective.
- White page backgrounds. Black or gray only for flashbacks and memories, and dark whenever there is one.
- Text and balloons inside the KDP safe area. 7 x 10 in, 300 dpi, with bleed. Full-bleed art is fine.
- Actions in beats, everyone on their own side, spaghetti spreads from where the bullet hits.
- Red is the one spot color; blue only for Melikoi.
- 35 to 45 pages, or shorter if it is tighter. Suggest a title and two alternatives.
- No drawing AI: Blender and the ink scripts only. Build what the panels need; there is no film for this chapter.
- Branch `manga-chapter-12`. (Written before the approval; the approved chapter is on main.) Leave chapter 11 (`manga-chapter-11`) and the Volume 2 book (`models/manga/book-2` on `shrimp-detective-volume-2`) alone, and avoid shared changes that collide with chapter 11.
- Chapters 9 and 10 are made elsewhere: do not draw them, guess their plots or depend on them.

## Open

- **His bullets:** he runs out in chapter 7 and picks one from the bullet tree in chapter 8. This chapter needs at least five. Whether he has them again depends on chapters 9 and 10.
- The Melikoi mismatch with chapter 5, in SCRIPT.md.
