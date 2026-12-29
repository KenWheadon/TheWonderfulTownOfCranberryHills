# Chapter 11, JOY RIDE: hand-off

December 29, 2026: the script and rough, lettered pages of the whole chapter are done. Nothing has been rendered at full size. Work goes on from this branch, `manga-chapter-11`. No PR, no merge to main.

## Ken's story, in his own words

First message:

> And then 11 and 12, I feel like 11 would be good to have him going on a date with his wife, and they should go to an amusement park, and unfortunately when they're on different rides, all he can look at is issues with the rides for why the rides are a crime. So then he not only shoots the person running the ride, but then the ride itself goes amok. So they crash but are okay in a miraculous way. And they go through 3 different rides like that. But at the end, they go through let's do a Ferris wheel, a roller coaster, and then finally they do one of the booths where you can play a game and try to win a prize. He ends up turning everything to spaghetti, but ends up actually winning them the prize. So she gets this giant plush, and then he's like, perfect. And unfortunately for some reason something happens. She's like, oh my goodness, this plush I think was made with child labor. And then he's like, and she goes, oh, not again. And that's where it ends.

Second message, a minute later. This ending replaces the one above:

> Or go like he'd say, and that's, and she says, a crime. And that's when she grabs the gun and shoots it, and it turns to spaghetti.

Chapter 10, in the same message, is "just like a one-off after chapter 9's conclusion to the 3-part arc", about the fashion police.

## Done

- [SCRIPT.md](SCRIPT.md): 45 pages with the cover, page by page, with a table of what is planted and where it comes back. It says what the pages say.
- [park.py](park.py): the park, run in Blender and looked at. Also the three operators: `wheelman`, `coasterman` and `barker`, new people in straw hats and red bow ties.
- `scenes.py` (what stands where), `panels.py` (pages, panels, cameras), `letters.py` (every word and sound), `film.py`, `nest.py`, and the ink rules for chapter 11 in `../film/ink.py`.
- Rough pages of the whole chapter, checked against the list in PANEL-GUIDE.md.

## Next: Ken's edits on these roughs

On December 29, 2026 Ken set a new order for every story (storyboard, film, graphic novel), and then said to edit Joy Ride "as it is for now". So this chapter goes on without a film.

1. His notes, on the roughs. The first one, written about chapter 12: Shrimp Detective does not say "he" or "she" about people, he says "it". His lines on pages 1, 14 and 23 are changed. That is our reading of the note; Ken has not confirmed it.
2. After his okay and not before, full size: `cd ~/w; bash film11/render.sh $(python film11/panels.py)`, then `python film11/page.py`. Put the inked pictures in `print-art/` and the pages in `models/manga/pages/joy-ride/` at 2138 x 3075, `00.png` is the cover, and tell the Volume 2 book thread.

## Choices made in the draft (mine, not Ken's; he can change any of them)

- Title: **Joy Ride**, a ride and a crime. Two others: **Fair Game**, **Date Night**.
- The setup: she asks for one evening with no crimes, and he promises. He breaks it three times, and then she does the last one herself.
- A reason for each ride, each worse than the last. The wheel is loitering ("No place to be."). The coaster is a robbery ("Wallets, phones and jewelry in the box!", "Hands up, everybody!"). The booth is kidnapping ("One of these little guys goes home!", "Nobody goes home.").
- He says "And that's... a crime." at every ride, so that she can finish it at the end.
- What makes the rides go amok: the operator's noodles pull the lever from SLOW or FAST to DON'T. The loose wheel then knocks a piece out of the coaster's track, and the coaster lands in the first operator's spaghetti.
- The booth's sign says KNOCK EVERYTHING DOWN. WIN THE BIG ONE. So he does.
- The plush is a bear. Its label says MADE BY KIDS, FOR KIDS. AGES 3 AND UP. The joke stays on the label: no child is shown or hurt.
- Six shots: wheel 1, coaster 1, booth 3, and the last one is hers.
- Sides: Salandra left, Shrimp Detective in the middle, whoever is shot on the right. On the coaster, side views work better with him in the seat nearer the camera. At the end he is left, she is in the middle, the plush is right.
- Cast: Granny, the Cyclops, the librarian and the bongo man ride behind them on the coaster. The three operators are new.
- 45 pages is an odd number on purpose. The Volume 2 plan assumes an odd length here (37) to keep left and right pages true, so the page numbers after this chapter move.

**To check:** chapter 8 leaves him with one bullet. This draft gives him a full gun. Chapters 9 and 10 were not available here, so check it against them.

## Notes for building it

- There is no film for this chapter. The base is Root Cause: `python models/tools/setup_film.py root-cause --to ~/w`, then rename `film/` to `film11/`, lay this folder over it, and link the shared scripts from `../film/` into it (`comic pack exr ink seams page book contact melt spag trim screenbook sheets`).
- It has Salandra (`opinion.salandra()`), Shrimp Detective (`shrimp.shrimp()`), the revolver, and `rider.Rider`, which seats people with their feet on a floor. That is meant for the wheel's cars and the coaster.
- Poly Haven was blocked in the sandbox used here. Nothing planned for the park needs it.

## Rules from the brief

- **Ken sees the script and rough low-resolution pages of the whole chapter, lettered, before any full-size inked render.** One light PDF for his phone, not two copies. The full render waits until he says the roughs are good.
- Run the rough-page checklist in [PANEL-GUIDE.md](../../PANEL-GUIDE.md) first, and fix what fails.
- Keep his beats and their order. Fill in only what they need. Length: about 35 to 45 pages.
- A real setup and an actual funny joke. He sent an earlier piece back because "it lacked setup. It lacked the actual funny joke." He likes literal, deadpan logic, and payoffs that call back to something planted earlier.
- The name is Shrimp Detective.
- Page backgrounds are white. Black or gray only for flashbacks and memories, and dark whenever there is one.
- Words and balloons stay inside the KDP safe area: 7 x 10 in, 300 dpi, with bleed. Full-bleed art is fine.
- Stage every action in beats, everybody on their own side. Turning to spaghetti spreads from where the bullet hits. Red is the one spot color.
- No drawing AI: Blender and the ink scripts only.
- Leave `models/manga/book-2` on `shrimp-detective-volume-2` alone. Do not draw chapters 9 or 10, or guess their plots.
