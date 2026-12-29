# Chapter 12: hand-off

Stopped on December 29, 2026, because Ken is moving the work to his Movies project. **Only the script is drafted. No code, no renders, no pages.**

## Ken's story, in his own words

> Then the chapter 12, I'm thinking it would be good to have another one-off. This one more just on the comedy side. Well, the last one was a little bit of like romantic. This one would be pure comedy. He should actually be in court because, you know, of all the people who's been turned into spaghetti, he has actually been brought to court. However, they can't charge him because all the benches are being turned into spaghetti. And the judge is like, well, clearly, it's you. And he's like, what do you mean? He's like, well, all the crimes that you're being accused of have you turning things into spaghetti. And then he's like, no, there's another guy that also turns things into spaghetti. The judge is like, oh yeah, really? It's like, yeah, I have an eyewitness. And he brings up eyewitness, and eyewitness is like, yes, it's a shrimp in a trench coat that turns things into spaghetti. And the judge is like, so you? And he's like, no. He's like, okay, well, where is this guy? He's like, we can't, why can't he go on the witness stand? And it's like, oh, well, I turned him into spaghetti.

## Done

- Read the guides, the code of the courtroom films, and the pages of chapters 4, 5, 7 and 8.
- [SCRIPT.md](SCRIPT.md): first draft, 36 pages with every line. Not shown to Ken yet.

## Not started

1. `film.py`, `shots.py`, `panels.py`, `letters.py`, `turns.py`, `render.sh`, `inkall.sh` for this folder, and its ink rules (`BOOK=='12'`) and page count in the shared scripts.
2. The courtroom for the panels, rough pages, the check of the roughs, the light PDF.

## Plan for the pictures (planned, not tested)

- **Workspace:** `python models/tools/setup_film.py noise-complaint --to ~/w`. That film has everybody needed: `court.py`, `gown.py` (judge, prosecutor), `moth.py` (Dennis), `ew.py` (Eye Witness), `mel.py` (Melikoi and his hat with the tag), `shrimp.py`, and `noise.py` (the two officers; `keepers()` makes the beret, glasses and baguette). Rename its `film/` to `film12/`, start from `source/film7/film.py`, and link the shared scripts from `source/film/`. `film_court.py` shows how the judge holds his gavel and how Dennis's wings are placed; `shots_court.py` has their poses.
- **The court:** the sign in `court.room()` says PARKING COURT and must say PASTA COURT. The jury seats are at `JX`, `JY`; put a meatball (`food.blob`, `food.BEEF`) on each instead of the cones. Make every bench one object of its own, so that it can turn. `court.gallery()` joins nothing: its benches are loose boards behind a railing.
- **Sides:** Shrimp Detective is on the left in every encounter. For the benches, look towards +x (he stands by the tables, the benches are behind him). For the judge and the witness stand, look towards -x.
- **Turning a bench:** `melt.melt()` takes any list of objects, so it should work for furniture as it does for people.
- `comic.py` reads the last characters of the folder name and lists chapters by one digit, so `film12` needs adding there (voices folder), in `ink.py` and in `trim.py`.

## What was found about the machine

- `pip install bpy` gave 5.3.1 on Python 3.13; it also needed the system package `libtbb12`. `opencv-python-headless`, `scikit-image`, `OpenEXR` and `img2pdf` install from PyPI.
- Poly Haven was blocked, so set up with `--no-download` there. The motion capture clips came from GitHub (77_02, 16_15, 37_01, 88_06, 70_05).
- No test render was made, so whether the courtroom draws without the Poly Haven files is unknown.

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
- Branch `manga-chapter-12`. No merge to main and no pull request. Leave chapter 11 (`manga-chapter-11`) and the Volume 2 book (`models/manga/book-2` on `shrimp-detective-volume-2`) alone, and avoid shared changes that collide with chapter 11.
- Chapters 9 and 10 are made elsewhere: do not draw them, guess their plots or depend on them.

## Open

- **His bullets:** he runs out in chapter 7 and picks one from the bullet tree in chapter 8. This chapter needs at least five. Whether he has them again depends on chapters 9 and 10.
- The Melikoi mismatch with chapter 5, in SCRIPT.md.
