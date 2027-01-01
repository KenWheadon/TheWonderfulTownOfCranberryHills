# How to stage a manga page

Read this before you plan panels. It comes from the creator's notes on the redraw of chapters 1 to 6. Nearly every note was the same one: **a reader who only glances at the page must know who did what to whom.** How to make the pictures is in [COMIC-README.md](source/film/COMIC-README.md).

## Before the first page

A new idea goes straight to rough pages, without a storyboard or a film: [the steps](../../AGENTS.md#from-an-idea-to-a-graphic-novel).

- **No film:** the pages are the first place where the pacing shows. Write the script first, with what is planted and where it comes back. Then go through the [check](#check-the-rough-pages) strictly, because nothing has tested the jokes yet.
- **There is a film or a storyboard:** take over its story, lines and pacing. Then adapt it, because a page is not a screen. A pause becomes a silent panel, a big moment a full page, a movement a few beats. Leave out what only works with sound or motion, and add a line where a picture needs one.

Either way, show rough, lettered pages first. The full-size render waits until it is asked for.

## The rules

**1. Stage every action in beats: get ready, do it, see the result.** One picture of the middle is not enough. Let him say what he is about to do.
- Tasting the crime: he holds up the fork, "Now for a taste of the crime", the slurp, "Needs garlic."
- The wallet: he sees it, picks it up, opens it, spaghetti flops out, "Counterfeit."
- A meatball leaves: at the edge of the table, in the air, rolling out of the door.
- A standoff: his pistol comes out, their cards come out, and only then everybody facing each other.

**2. Name it, then show it.** In the surgery: "Scalpel", the scalpel is handed over, the scalpel is used. Then the fork, then the parmesan, each the same way.

**3. Every result needs a cause we can see.** If shots miss, he is dodging them. If the trigger will not move, we see the noodle finger bend on it, and he says it is too limp. Something must also lead to the next scene: the hot dog vendor asks "And what about for your wife?", and that sends Shrimp Detective back to her.

**4. Turning into spaghetti starts where the bullet hits, and spreads from there.** Show the shot, the hit, half person and half noodles, then the collapse. Never jump from one small part to the whole: the frog's tongue needed panels of the spaghetti climbing up it.

**5. Keep everybody on their own side.** If the shooter is on the left and the target on the right, they stay there in every panel until it is over, close-ups too. The bullet flies from the shooter's side to the target's side. Put both in one picture before or during the shot. In chapter 3 the target jumped from the right to the left, and the bullet seemed to come from nowhere.

**6. When a moment is still unclear, make it simpler, not longer.** Fewer panels, a bigger target, a plainer pose. Shooting Spaghetti Hands in the noodle fingers, with a ripple up his arms, was confusing at any length. A shot in the body reads better.

**7. What the line is about is in the picture, large.** "Oh, like this?" needs the gun in the frame. The face of whoever talks is near the middle, not in a corner.

**8. The first picture of a thing shows all of it.** Clear outline, its usual colour, nothing in front, a panel of its own if the joke needs it. The hydrant in chapter 5 had to be red, whole, and plainly wearing the hat.

**9. Two panels of the same pose are not movement.** Draw the movement: motion blur on a waving hand, speed lines behind a falling meatball, strokes where it lands. If somebody's work is the joke, like the hot dog vendor's tongs, toss and squirt, give each step a big close-up.

**10. Each panel shows something new.** Between two pictures of the same person, cut to what they are looking at: Shrimp, the moth's eyes, then "Too normal." Do not split somebody into head, gun and feet when one full figure says it better. A last page is one strong full-page picture, without a close-up above it.

**11. Give the big moments room.** A stare-off goes back and forth: him, the meatball, him, the meatball sweating, him sweating. The saddest or grandest picture of a chapter gets a full page, like the tear in the moonlight.

**12. Do not copy the film's camera.** Look from the floor or the ceiling, put the gun in our face, go in to one eye, tilt, slant the gutters, let figures break the border. Rules 5 to 8 still come first.

**13. The page is white. Flashbacks are dark.** Gutters and the page around the panels are white (`bg='white'`, the default). A black page tells the reader that this is a memory, a flashback or thinking back, so every flashback page gets `bg='black'` wherever it can, and never any other page. A flashback that is only one panel on a present-day page gets a dark caption (`dark=True`). A dark picture inside a panel is fine; a dark page is a signal. (Creator's notes, Dec 29: the black pages in chapters 1 to 6 were confusing and were made white; Finger Food's "ten years ago" pages went dark, and so did all of Fresh Pasta, which is told as a memory from start to finish.)

**14. Every word stays inside the safe area, balloon and all.** That is 150 px (0.5 in) in from every edge of the file at print size: the cut on three sides and the spine on the fourth. `page.py` moves the whole balloon, outline included, inside it; lettering drawn any other way must be checked by eye. Only pictures may run to the edge.

## Every panel earns its place

These come from the creator's notes on the first roughs of Crime of Fashion (chapter 10). The notes were mostly about two things: **panels and lines that told the reader something twice, and jokes that were mentioned but not shown.**

**15. Show each beat once, in its best picture.** Three witnesses said "No" in a group picture, and then the next page showed a close-up of each of them saying nothing. The "No" now sits on each close-up, and the group picture before it is gone. If two panels carry one beat, keep the stronger one and give it the words of both.

**16. Go straight from the talk to the thing.** The man in sandals was seen talking to Shrimp Detective, then his face came, and only then his sandals. The face added nothing. Now he talks, with both lines in one bubble, and the next picture is the sandals.

**17. When the joke is how something looks, go in close and clear everything behind it.** The bait's outfit was in three small panels in a row, in front of a busy street, and nobody could see how bad it was. Give each terrible thing the whole width of the page, on plain red or black, and then show the whole man once.

**18. Show a gag growing before you show its total.** "Take it off", and then a mountain of coats, skipped the fun. Now one coat comes off, "And that one, too", and coat after coat follows while the heap grows behind him. Only then "How many?!" and the mountain. Let one detail climb with every step: the labels say 2006, 2005, 2004, 2003, and at last 1982.

**19. Cut a page that explains what nobody asked.** A whole page told why the Fashion Police had gone after the other victims. They are the fashion police and the victims were badly dressed, so there is no deeper reason to give. If a question comes out of nowhere, first ask whether the page is needed at all, before you write a way into it. Then go straight to the next thing that matters.

## Words

- The manga may differ from the film, and may add a line when a picture needs it. Say so in the chapter's notes.
- Spread a caption over the panels of the page: "It was obvious she was mad." / "So I gave her space. Eleven days, in fact." / "But nothing changed."
- A flashback says when it is, as drily as possible: "Literally two days ago."
- Prefer a line with a joke or a reason in it to a plain reaction. "Wait" became "Wait... it's not like you to drop a meatball." "Oh, Shrimp Detective" became "Well, that's darn unfortunate."
- Set up a stunt with a line. "It's just a game. You should see how it plays." Then the sword comes down.
- Cut a caption that says what the pictures make plain. "I needed the worst dressed man in the city" went, because three close-ups of his outfit say it.
- Say what "it" is. "Then we cut it off" became "If you won't take it off, we'll cut it off."
- Count who is meant. There are two officers, so "But the shoes were incredible" became "But their shoes were incredible."
- Let a caption lean into the next page: "I blended in." / "And waited." / and as the police car pulls up, "And it didn't take long."
- A surprise from outside must belong to this story's world, and touch what was set up. "It is midnight. Trench coats are back" made no sense. "All units. New fashion update. Trench coats are back in. All expiry tags are null and void" is what a fashion police radio would say, and it undoes the labels.
- Turn a line toward people, not toward the subject. "Not their bodies. Their outfits." became "Not their bodies. Their feelings." It is funnier, and it does not give the case away on page 2.
- Let him join in when he is accused. They read out "Monday. Tuesday. Wednesday. Thursday...", and he helps: "Oh, Friday too."
- The last line pays off something from earlier. "I know." became "I paid forty.", after the $9.99 tag.
- Titles are capitalized: The Wonderful Town of Cranberry Hills. His name is Shrimp Detective.

## Check the rough pages

Do this on the small roughs, before the full-size render. Fix each no.

1. Cover the words and write one sentence per panel about what you see, from the picture alone. Is it what the script says?
2. Does every action have its before, its middle and its after?
3. Is the cause of every hit, miss, fall and change on the page?
4. Is everybody on the same side as in the panel before?
5. Is the thing the line is about in the picture, and the speaker's face clear?
6. Can you tell what each new object is without knowing the script?
7. Does anything that moves look as if it moves?
8. Is any panel only a repeat of the one before, or of the one after? Take it out, and move its words.
9. Is the last page the strongest picture, and the last line the best one?
10. Lay all pages out small, side by side. Do three pages in a row, or every BANG!, use the same camera? Change it: from the floor, from above, over his gun, from inside the shelf, from behind the thing he shoots at.
11. Does everything he shoots, a bottle or a window too, have a picture in which it is half spaghetti?
12. Seen from behind, does his tail hang straight down? It reads as something else. Turn him, or leave it out with `tail=False`.
13. Take each page out in your head. If the story still works and no joke is lost, cut it.
14. Read each caption next to its picture. Does it say anything that the picture does not?
15. Does every question and every "it" follow from the panel before?
16. Is the thing that makes a joke funny large, and does it stand out from what is behind it?
17. Does every pile, crowd or big number have the steps that lead to it?

## When a chapter goes into a volume

**Take the end notes out of every chapter.** That is "From the mind of Ken Wheadon, The Wonderful Town of Cranberry Hills" and the motion capture credit. The volume says all of that once, on its copyright page, so check that it is there.

- If the note has a page to itself, leave that page out. If it sits on the last story page, letter that page again without it. "To be continued" is part of the story and stays.
- Do this in the volume's own copy of the page. The chapter on its own keeps its notes, because there they are the only credit.
- Do it for rough pages too, and look at the last page of every chapter before you send the book.

## Notes and page numbers

- Save the inked pictures in [`print-art/`](print-art/) with every chapter, so that a change of words needs no render.
- Extra pages move every later chapter. Change only your chapter's line in `SPAN` in `trim.py`, and number the later chapters again once, when the notes on all chapters are settled.

## Lessons from the Volume 3 review rounds (creator, Dec 2026)

Distilled from three full review rounds of chapters 13–18. Each round removed a layer between reader and joke: story confusion, then reading confusion, then physical confusion. Check new chapters against all three layers before showing roughs.

**Physics must obey itself, even when the world is absurd.**
- A shot's red line stops at what it hits — a cigarette, a frog — never extends past the target.
- The revolver follows the reference sheet: cylinder swings out attached on its central axis, seven chambers, seven bullets everywhere. Counts matter when the reader is invited to count ("These are my last seven"), and then every BANG is countable — four shots, four red lines.
- Attach identifiers to the model, not to the panel: Dart's flat scar below his blind white eye, Lime's visor. Independently positioned details drift and read as errors. A seeing pupil is drawn big so a blind eye reads by contrast.
- Anatomy inside the gag stays connected: pupils visible in a slurp, crab claws attached to their spaghetti, a bottle right way up with a drip that makes sense, hands that are hands, not blobs. A different character's gun looks like a different gun.
- Panel shape matches subject shape: a tall spaghettification does not live in a horizontal strip; a BANG from the panel above never cuts off a head.

**Dialogue commits.**
- Definite beats questioning: "He has a gun!" not "Is that a gun?!"; "I love Nan" not "I really like Nan"; "rules the world" not "has all the power."
- Shorten by removing filler the picture already carries: drop "just," "well," "you know" when a neighbouring panel uses them or the staging says it. Broader statute-like phrasing is funnier: "Family cannibalism is a crime."
- A throwaway line still needs a transition into the next beat ("To dinner?" → "Let's take him out to dinner").
- Group lines are said by the whole group, bubble close to them, bodies in frame.

**Placement is pacing.**
- Bubbles and sound effects never cover the speaker, the subject, or bleed into the panel above/below when there is room in their own panel. SKRRRT goes upper right; the drift is the picture.
- Signs and captions appear only when the reader is meant to read them, and reveal timing is a joke mechanism: costs one coin first, not paying is a crime only as he commits it.
- Remove what the reader already knows: tire marks, ground fire, repeated staging, a second showing of the same pile. Trust memory.
- Emphasis goes to the exact detail the character obsesses over, at the moment he notices it — red on the unit price only, zoom on the face, the hand, the cart.
- **Regression check:** a redraw can lose what the previous version had — dialogue text, a joke beat, a distinct character model duplicated. Compare against the previous version, not only against the notes. Character-truth vetoes outrank staging: Shrimp does not smile broadly; the Cyclops always spews pastrami. Reloads happen off-panel unless the reload itself matters.

## Pre-delivery checklist (anti-regression)

Redraws start from notes; regressions happen because nobody inventories what the previous version had. Before delivering a redrawn chapter:

1. **Beat inventory:** list every dialogue line and joke beat in the previous version. Each is accounted for: kept, changed per a note, or cut per a note. Nothing silently lost.
2. **Character model registry:** every named character in the chapter is a distinct model; no duplicates standing in for two people. Identifiers (scar, visor, blind eye) are attached to the model.
3. **Side-by-side contact sheets:** old and new pages at thumbnail size, compared before delivery. Doubled text, dead space, and repeated staging show at that size.
4. **Character sheets:** one sheet per recurring character — model views, identifiers, proportions, signature props, expression range (including what they never do), voice lines. Volume 3 cast: [CHARACTER-SHEETS.md](CHARACTER-SHEETS.md); wider town to follow.
- **Never show the joke before it lands:** no surprised-reaction panel before the BANG, no picture of the spaghetti son before the dinner reveal. Prop continuity carries causality — gun in and out of the cookie jar, vacuum part still in hand when it becomes spaghetti. Falls obey direction: a thing bumped from the right tilts and falls left.
- **Dictation hygiene:** the creator's spoken affirmations ("yeah") while giving notes are thinking aloud, never dialogue. Only clearly quoted lines go in bubbles.

## More Volume 3 lessons — design it right first time

- **Caption reading order:** time captions ("The next day," "That evening") go at the top, read first, inside the panel they belong to. A caption at the bottom is read after the joke it sets up.
- **Intimate beats get over-shoulder cameras:** two people deciding something — over her shoulder to him, over his shoulder to her. Foreground the couple; use the space.
- **Crop to the character moment:** background is secondary and must not block faces (a list, a sign, a shelf). Dead space and competing halftone/noise are cut or faded (stripes at half opacity); characters use the full panel, never tiny in a big room.
- **Prop continuity across panels:** the same bottle is shot and spaghettified, not its neighbour; only items actually shot turn; the cart is where spaghetti can land and where hands can grab; window holes, seating, and positions persist. Nobody hovers; thumbs on the correct sides.
- **SFX must not read as a different action:** BAM reads as shooting — a kart crash is CRASH. Squeaks vibrate the cart, not a spiky wheel. No stray katakana in an English book.
- **One text system:** square narrator boxes for internal/setup lines, speech bubbles for speech — consistently, every chapter. Doubled competing lines are one line, chosen.
- **Never repeat staging:** same characters/situation means new angle, zoom, or perspective each panel. A beat already shown (tire marks, ground fire, son spaghetti) is not shown again.
- **Review methodology:** visual defect claims require full-page high-resolution renders viewed individually. Thumbnail/contact-sheet scans produce false flags (floating parts, model regressions) and miss real issues (dropped jokes, speaker attribution, zoom). Script/dialogue-layer checks are reliable at any scale; visual claims are not.
