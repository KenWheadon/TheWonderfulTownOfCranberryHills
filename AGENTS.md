# For AI assistants

This repository holds the Cranberry Hills films, their code, the wiki and the Shrimp Detective manga. Pull `main` before you start, and again before you say that something is missing or cannot be done: the guides change often.

| Before you | Read |
|---|---|
| Come up with an episode, write a script or judge an idea | [STORY-GUIDE.md](STORY-GUIDE.md) |
| Make a commercial for a business in the town | [COMMERCIAL-GUIDE.md](COMMERCIAL-GUIDE.md), then [models/AGENTS.md](models/AGENTS.md) for the building |
| Make or change a film | [models/AGENTS.md](models/AGENTS.md). For Mr. Finley, Dry Eye Eel and the Tracksuit Crab also [models/AVATAR-FILMS.md](models/AVATAR-FILMS.md) |
| Record a voice line | [models/VOICES.md](models/VOICES.md#record-a-new-line) |
| Work on the manga | [The steps](#from-an-idea-to-a-graphic-novel), then [models/manga/PANEL-GUIDE.md](models/manga/PANEL-GUIDE.md) for how to stage a page, [models/manga/README.md](models/manga/README.md) for the rest |
| Put a chapter into a printed volume | [When a chapter goes into a volume](models/manga/PANEL-GUIDE.md#when-a-chapter-goes-into-a-volume): its end notes and credits come out |
| Write about a character or an episode | [wiki/README.md](wiki/README.md) and [sources/scripts.md](sources/scripts.md) |

## From an idea to a graphic novel

**A new idea goes straight to rough graphic novel pages.** It needs no storyboard and no film first. The creator decided this after Joy Ride (chapter 11) and Bench Warrant (chapter 12) were made that way and came out well, and because it costs about half as much.

1. **Script and rough pages.** Write the script with [STORY-GUIDE.md](STORY-GUIDE.md), then draw and letter the whole chapter small, by [models/manga/PANEL-GUIDE.md](models/manga/PANEL-GUIDE.md). Send both as one light PDF.
2. **Notes.** Change the roughs until the person you work for says that they are good.
3. **Print size.** Render at 300 dpi only when they ask for it. An okay for the roughs is not yet that.

- **If the story already has a storyboard or a film,** start from it: take over its story, lines and pacing, then adapt it to the page.
- **If the roughs have a problem with pacing or a joke** that changes to the pages do not solve, offer a storyboard video: the rough panels, timed, with rough voices. Bench Warrant has [one](models/manga/source/film12/storyboard/bench-warrant-storyboard.mp4). Make a whole film only when they ask for a film.

This is about the graphic novel. A film still starts with a storyboard: [models/AGENTS.md](models/AGENTS.md#how-a-film-is-made).

## Rules for everything

**Voices: Kokoro for most characters, ElevenLabs for the ones who had it.** Record background, minor and new characters with [Kokoro](https://github.com/thewh1teagle/kokoro-onnx), which is free and runs locally. A character who has an ElevenLabs voice in [`models/voices.json`](models/voices.json) uses that voice again when ElevenLabs is connected and has credits left: check first with `record_line.py --elevenlabs-check`, and if it says no, use Kokoro for that character and say so in your report. Never make an account or buy credits. See [models/VOICES.md](models/VOICES.md).

**The shrimp in the trench coat is called Shrimp Detective**, never "Detective Shrimp". This goes for covers, titles, credits, notes and what other characters call him. "Shrimp" is fine for short, and his own lines stay as they are: "The name's Shrimp. I'm a detective." The rule is for him only. Two recordings from before the rule still say it the other way round: Melikoi in Served Cold (S17) and a cop in Noise Complaint (S36).

**Look for the cast before you create anybody.** Search [models/CHARACTERS.md](models/CHARACTERS.md), the [wiki](wiki/README.md) and [sources/scripts.md](sources/scripts.md) for every person in the idea, their family, friends and co-workers too. Somebody who has been in a film keeps that body, those clothes and that voice. Mr. Finley's wife and children were nearly invented a second time, although they are in Dry Eye Eel Cave.

**Change what the note asks for, and nothing else.** Before you redo a line, a shot or a panel, be sure which one is meant: quote it back, and if two could fit, ask. Every other recording and picture stays exactly the file it was. In Wanted a guess at "the line that isn't clear" re-recorded three good lines, and they had to be put back.

**When something is finished, put all of it in the repository:** voice lines, code, new characters, sets, props and graphics, the storyboard, and the new names in [models/CHARACTERS.md](models/CHARACTERS.md) and the voice files.

If something stops you, tell the person you work for at once, in plain words, with what would fix it.
## Model delegation (usage discipline)

Ken benchmarked Opus 5.6 / Sonnet 5.6 / Opus 5.5 / Sonnet 5.5: creative quality needs the best model (currently Opus 5.6), but most execution does not. Default sub-agents to Sonnet; escalate explicitly.

**Opus 5.6 — taste and decisions only**
- Story beats, dialogue, jokes, character truth
- Panel/scene composition choices, camera/positioning decisions
- Creative review and final pass on anything creative
- Writing the spec other agents execute

**Sonnet — execution**
- Code that implements a decided layout/spec
- Rendering, DPI exports (phone-review and 300 dpi), file wrangling, commits
- Fidelity/validity checks against a written checklist (panel guide, character sheets)
- Wiki/site updates, captions, thumbnails, boilerplate

**Rules**
1. Opus writes a short precise spec; Sonnet executes; Opus spot-checks the result. Redos burn more limit than the spec costs.
2. If a Sonnet task needs a creative call not covered by the spec, stop and escalate — never improvise creatively.
3. Batch mechanical work into one agent run (e.g. render all chapters at once), not one spin per item.
4. Keep central-chat context lean: specs live in files (MAP, REVIEW-NOTES, outlines); fresh chat per chapter/episode where practical.
5. A cheaper model producing work Opus must redo is not cheaper. When in doubt on a creative task, use Opus; when in doubt on a mechanical task, use Sonnet.
