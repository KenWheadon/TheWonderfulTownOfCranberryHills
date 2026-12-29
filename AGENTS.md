# For AI assistants

This repository holds the Cranberry Hills films, their code, the wiki and the Shrimp Detective manga. Pull `main` before you start, and again before you say that something is missing or cannot be done: the guides change often.

| Before you | Read |
|---|---|
| Come up with an episode, write a script or judge an idea | [STORY-GUIDE.md](STORY-GUIDE.md) |
| Make or change a film | [models/AGENTS.md](models/AGENTS.md). For Mr. Finley, Dry Eye Eel and the Tracksuit Crab also [models/AVATAR-FILMS.md](models/AVATAR-FILMS.md) |
| Record a voice line | [models/VOICES.md](models/VOICES.md#record-a-new-line) |
| Work on the manga | Check that its film is finished and approved ([the order](#storyboard-then-film-then-graphic-novel)). Then [models/manga/PANEL-GUIDE.md](models/manga/PANEL-GUIDE.md) for how to stage a page, [models/manga/README.md](models/manga/README.md) for the rest |
| Write about a character or an episode | [wiki/README.md](wiki/README.md) and [sources/scripts.md](sources/scripts.md) |

## Storyboard, then film, then graphic novel

Every new story goes through these steps, in this order. Do not skip one, also when the request only says "make a chapter".

1. **Rough storyboard.** Quick stills with the lines under them. This is the place to fiddle with lines, timing and pacing, because a change costs nothing yet.
2. **Film.** Only a film shows whether the pacing works and whether it is actually funny. Send it to the person you work for, and change it until they say that it is.
3. **Graphic novel.** Start only when they have approved the film. Take over its story, lines and pacing, then adapt it so that it is a good graphic novel: [models/manga/PANEL-GUIDE.md](models/manga/PANEL-GUIDE.md).

The creator's reason: "Jumping straight to the graphic novel really loses the process, which makes it and hones it." Joy Ride (chapter 11) was drawn as pages before it had a film, and that is what this rule is for.

Two chapters that were already drawn when the rule came are finished without a film, because the creator said so: Joy Ride (chapter 11) and Bench Warrant (chapter 12). Everything after them follows the steps.

If you are asked for a chapter that has no film, say so in one line and start with the storyboard. Corrections to chapters that are already drawn need no new film. Neither do covers and pages between chapters, such as the ads.

## Rules for everything

**Voices: Kokoro for most characters, ElevenLabs for the ones who had it.** Record background, minor and new characters with [Kokoro](https://github.com/thewh1teagle/kokoro-onnx), which is free and runs locally. A character who has an ElevenLabs voice in [`models/voices.json`](models/voices.json) uses that voice again when ElevenLabs is connected and has credits left: check first with `record_line.py --elevenlabs-check`, and if it says no, use Kokoro for that character and say so in your report. Never make an account or buy credits. See [models/VOICES.md](models/VOICES.md).

**The shrimp in the trench coat is called Shrimp Detective**, never "Detective Shrimp". This goes for covers, titles, credits, notes and what other characters call him. "Shrimp" is fine for short, and his own lines stay as they are: "The name's Shrimp. I'm a detective." The rule is for him only. Two recordings from before the rule still say it the other way round: Melikoi in Served Cold (S17) and a cop in Noise Complaint (S36).

**Look for the cast before you create anybody.** Search [models/CHARACTERS.md](models/CHARACTERS.md), the [wiki](wiki/README.md) and [sources/scripts.md](sources/scripts.md) for every person in the idea, their family, friends and co-workers too. Somebody who has been in a film keeps that body, those clothes and that voice. Mr. Finley's wife and children were nearly invented a second time, although they are in Dry Eye Eel Cave.

**Change what the note asks for, and nothing else.** Before you redo a line, a shot or a panel, be sure which one is meant: quote it back, and if two could fit, ask. Every other recording and picture stays exactly the file it was. In Wanted a guess at "the line that isn't clear" re-recorded three good lines, and they had to be put back.

**When something is finished, put all of it in the repository:** voice lines, code, new characters, sets, props and graphics, the storyboard, and the new names in [models/CHARACTERS.md](models/CHARACTERS.md) and the voice files.

If something stops you, tell the person you work for at once, in plain words, with what would fix it.
