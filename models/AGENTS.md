# Guide for AI assistants (and patient humans)

You are looking at a working film studio in Python. It has made 63 films and nine commercials. This page is about 45 of the films, and the commercials. The other 18, with Mr. Finley, Dry Eye Eel, the Tracksuit Crab and more, use other bodies and voices and have [their own guide](AVATAR-FILMS.md). The tone rules here hold for all.

This page tells you how to make the next one without learning everything the hard way.

## The world

Read [`../wiki/README.md`](../wiki/README.md) for characters, episodes and running jokes, and [`../sources/scripts.md`](../sources/scripts.md) for how a script looks. Keep to what the wiki says about a character. New characters are welcome.

Tone rules from the creator:

- Be ridiculous, absurd, wild and wacky. Not cute.
- Everybody is deadpan about it. The stranger the event, the drier the line.
- Do not push a joke too far. End at the strongest, funniest point. Cut any scene that repeats or explains the joke. Check this while writing, before you draw anything.
- Keep the cast the same from shot to shot. Viewers count people and notice numbers.

## How a film is made

These steps are for a story that is asked for as a film. An idea for the graphic novel needs no film: [its steps](../AGENTS.md#from-an-idea-to-a-graphic-novel).

A commercial for a business in the town is made the same way, but it has its own shape, pace and ending: read the [commercial guide](../COMMERCIAL-GUIDE.md) first.

1. **Cast check, script and shot list.** First [look for everybody in the idea](../AGENTS.md), families too, and reuse them. Then per shot: number, name, seconds, framing, action, lines.
2. **Rough storyboard.** One quick still per shot, with its lines and its seconds. Show it to the person you work for before the long render. Change lines, order, timing and pacing here, as often as it takes.
3. **Voices.** Record background, minor and new characters with Kokoro, which is free and runs on your own computer: `python models/tools/record_line.py`, see [VOICES.md](VOICES.md#record-a-new-line). Characters who already have an ElevenLabs voice use it when `record_line.py --elevenlabs-check` says ElevenLabs is connected with credits left, and Kokoro otherwise. Both write the word timings to `words.json`.
4. **Draft.** 768x432, 24 pictures a second.
5. **Sound, then the movie.** `mix.py`, then `join.sh`.
6. **Watch it for pace and laughs, and fix single shots.** A shot is data, so change it and render only that one. Go on until the person you work for says that it is funny.

## Start a new film

1. Choose the film in [films/](films/README.md) that is closest to yours in place and cast, and run `python models/tools/setup_film.py THAT-FILM --to SOMEWHERE/new-film`.
2. Rewrite `shots.py`. Keep its shape: a list called `SHOTS` of dictionaries.
3. Bring in other characters and sets by copying their module from the film named in [CODE-INDEX.md](CODE-INDEX.md), with the modules it imports. Prefer the newest film that has it.
4. Add branches to `build()` in `film.py` for new sets and actions.

Good starting points: `second-opinion` for Shrimp Detective, night streets and offices; `noise-complaint` for townspeople, a library and the police; `root-cause` for outdoors at night, caves and a talking tree; `farty-boys` for a song, singing and dancing on the beat; `tonys-pizza` for a commercial, a shouting seller, a camera that never stands still and big words on the picture; `rug-exchange` for people thrown in the air, a rug pulled out from under them and a shop front by day; `dennis-attorney-at-law` for a courtroom, things that get eaten with the bites left in them, and before and after pictures; `garys-snacks`, `suds-and-duds` and `first-national-bank` for a commercial for Volume 2, and for things that hit the camera, a break room, a laundromat and a bank counter; `melikoi-also-a-detective`, `doreens-diner` and `sole-mates-shoes` for a commercial for Volume 3, and for Melikoi's office, people who sit at a counter, honey, and a game show; `market-price` for flames, a shock wave, raining spaghetti, noodles that get slurped and a face in horror; `lunch-ends-at-two` for a diner by day, Kokoro voices and time that runs backwards; `nugget` for daytime, food and small characters; `the-bowl` for many characters at once; `mood-lighting` for new animal people and fire; `business-meh` for the frogs, snail, diner and office props; `no-standing` for the courtroom and bank.

## Files in a film folder

| File | Job |
|---|---|
| `shots.py` | The film as data: who stands where, camera, lines, timing |
| `film.py` | Builds and renders. `film.py board --shot S04 --at 1.2` for stills, `film.py draft --shot S04` for the pictures. Pictures already on disk are skipped, so delete a shot's folder to redo it |
| `mix.py` | `mix.py out/mix.wav` plays the music and places voices and effects |
| `join.sh` | Title, end card, sound, finished mp4 |
| `chunk.sh`, `part.sh`, `batch.sh` | Render what is missing, for a set number of seconds, then stop cleanly |
| `story.py`, `sheet.py` | Storyboard page |
| `check.py` | Finds black, missing or jumping pictures |
| `lips.py`, `words.json` | Lip sync |
| `actor.py`, `mocap.py` | Motion capture on any person, with reaching hands, gaze, planted feet, slow motion |
| `people.py`, `folk.py`, `character.py` | People built from the MakeHuman data in `kit/` |

Older films differ in small ways. Each film's own `README.md` beside its code says how.

## Conventions

- Metres and seconds. Z is up. The floor is z=0. People face -Y.
- A shot's times start at 0. Things that move are functions of the time in the shot.
- `base.fresh()` empties the scene. Call it before you import the character modules.
- `Actor(person, clip, at=(x,y), yaw=degrees, look=..., hands=...)` then `.bake(frames)`. Always give `look`, or the person stares at the floor.
- Faces have shape keys: `aa ee oo mm ff` for speech, plus `blink frown shock smile` and others per character.

[`examples/shrimp_portrait.py`](examples/shrimp_portrait.py) shows all of this in 30 lines.

## Lessons that cost time

**Looking right**
- Test movement with tiny strips, 6 pictures a second at 320x180, before any long render. Stills hide bad motion.
- Check in the stills that the prop the joke depends on is in the frame, and that nobody covers what happens behind them.
- Check five moments per shot, not one. Then look at a contact sheet of the finished pictures.
- Wide open mouths push gums through the cheeks. Shrink the teeth and cap the opening.
- A head that bends down pushes neck skin through the shirt. Hide the skin below the collar.
- Twisting a wrist more than about 90 degrees needs `twist=1` in the hand settings.
- Motion capture turns after a few seconds. Check with `sticks.py` which part of a clip walks straight.
- Fast small objects smear. Set a short shutter on that shot, for example `shutter=.12`.
- One moment on one person is one shot. Two shots in a row with the same framing show small jumps at the cut, because sways, glances and faces start again at each shot's 0. Join them into one shot, or change the framing plainly. In Fresh Pasta, eyes shut, "Hold it" and the flash became one 5.2-second shot.
- Mouths must move with the voice. For each speaker, render the middle of a line and a pause: open in one, shut in the other. In the first Wanted the children's mouths ran a second or two beside their voices. Small faces need wider mouth shapes and a closer shot when they talk.
- A motion clip that ends leaves a runner standing or jogging on the spot. Look at the last second of every walk and run. `loop=1` on a person (`Loop` in [`mocap.py`](films/market-price/film/mocap.py)) repeats the last whole stride.
- When a thing changes hands, show both hands on it. In [`hunt.py`](films/market-price/film/hunt.py), `to=('w','Left',3.45)` on a sack passes it to somebody else, and `snatch` lets one person slurp a noodle out of another's hand. If two things cross, pass them at different heights, so that both stay in view.
- In an extreme close-up the small sway of a body carries the face out of the picture. Look at the last frames, and let the camera drift with the head.
- Text that matters gets a close shot, held long enough to read it aloud once. After that, show the same prop wide and short.

**Pace**
- Mood Lighting was cut three times. Shots of 4.3 seconds on average did not hit, 2.5 was too tight, and about 3 was right. Cut the talk around a gag, and leave a second after it.
- A line can run on into the next picture. Put it in the first shot's `vo` only, end that shot in the middle of the sentence, and show the listener: in [Market Price](films/market-price/) the chief talks on while Shrimp Detective slurps. Leave the line out of the second shot, or it is heard twice.
- When you are told to study another film, take its structure, not its surface. Noise Complaint has sudden loud jumps because it is about noise. Copied into Mood Lighting with added explosion sounds, they had to come out again.

**Cutting to music** (optional, for a film with a song or a strong beat; from [Farty Boys](films/farty-boys/), whose energy and timing the creator loved)
- Choose a tempo that comes out in whole pictures. At 120 beats a minute a beat is 12 pictures and a bar is 2 seconds, so shots of 2 and 4 seconds always cut on the beat. Its song shots last 2.8 seconds on average.
- Write and time the song first, then the shots around it. Moving a cut later is easy; moving a note moves every mouth.
- Put everything on the same beat: hips, lights, speaker cones, sparks, the bouncing car. Separate clocks look like noise, one clock looks like energy.
- Go wide when the whole body is the joke. Alternate with 2-second close-ups and inserts (a shoe, a face), so the wide shots stay fresh.
- Give two dancers the same step a quarter or half a beat apart. In perfect unison they look copied.
- Dance steps are in [`moves.py`](films/farty-boys/film/moves.py), for any `Actor`. More, called out by name and mixed into each other, are in [`dance.py`](films/shrimp-dance/film/dance.py). For a new film with its own rooms, [`film.py`](films/say-it-out-loud/film/film.py) and [`acting.py`](films/say-it-out-loud/film/acting.py) of Say It Out Loud know nothing about their story: `shots.py` and `place.py` say it all. How the song was made: [VOICES.md](VOICES.md#a-song).
- Leave the band out of the silence completely, and hold it for a second or more before the small sound.

**Getting notes back**
- Listen to every line on its own before the render. A high-pitched child's voice and a short grunt ("Hm") were the two lines the creator could not make out in Fresh Pasta. Give every moment a real line, and keep a child's voice slow, at most +2.5 semitones.
- Open with one plain line that says what is at stake ("When I was seven, I had one rule."). The first draft's opening, without it, was not understood.
- Send the new storyboard after each round of notes, before rendering again, and render only the shots that changed.
- `mix.py` and `join.sh` name shots by id (`T('S20',.55)`, the end credit on the last shot). After you add, join or remove a shot, search both files for every id and move it, then look at the first and last seconds of the film. Fresh Pasta's credit once landed on the wrong shot this way.
- Before you send a finished film, look at it as the creator would: does every action that is mentioned happen on screen, does every person keep moving, is the speaker's face in view for a short line, is the last shot the funniest? The [table of changes to Market Price](../STORY-GUIDE.md#what-two-rounds-of-notes-did-to-one-film) shows what to look for.
- Cutting is cheap. Taking out a shot or ending it sooner needs no new pictures, only new ids, sound and joining.
- When the ids move, rename the finished picture folders in `out/draft/` to match instead of rendering them again.

**Speed**, measured on a 4-core machine with no graphics card
- A draft picture takes 2 to 10 seconds. A 90-second film takes 2 to 4 hours.
- Render three shots at once. Five ran out of memory with 16 GB. Water, crowds and animals need 4 to 7 GB each, and so do shots with seven or more people.
- With a locked camera, render only the part that moves over one clean still (`region` in `film.py`). Render the whole picture when a flash lights the room or something fast crosses it.
- Never render the same shot twice at once: both write to the same temporary file.
- With a graphics card, set `scene.cycles.device='GPU'` in the renderer and everything changes for the better. This is untested here.

**Sound**
- Master every render for a phone, recuts and single fixed shots too: voices clear above music and effects, the whole film even and loud, about -14 LUFS. [AVATAR-FILMS.md](AVATAR-FILMS.md#sound-that-works-on-a-phone) has the recipe. Older `mix.py` files aim for -15 and do not check each line, so do not copy their last step.
- Very short lines get lost. "That's when they raid." could not be understood; "That's when, they raid the house.", slower, could. If you cannot listen, transcribe each finished line with a speech recognizer if you have one, and say in your report that nobody has heard it.
- Run the speech recogniser over the finished mix too, scene by scene, not only over the single lines.
- Do that for every line in the finished mix, before anybody watches the film, and fix each line that comes back wrong or rude. [`hear.py`](films/lunch-ends-at-two/film/hear.py) from Lunch Ends at Two does it: it checks each line alone, in the mix, and as a phone in a noisy room plays it. Put your own film's lines in its `SAY` list. In that film a cuckoo's call sounded like a swear word, and the check caught it only after somebody had watched the first cut.
- `mix.py` prints how loud voices, effects and music are in each shot. An effect that carries a joke must not be far below the crowd: the first "Yummy" slurp was 17 dB under it and could not be heard.
- Shot start times must add up rounded picture counts, or the sound drifts.
- Cut long voice recordings by loudness, not by transcript times. See [VOICES.md](VOICES.md).
- In a two-pass ffmpeg encode, give both passes the same number of frames, and feed a numbered image sequence. A list file lost the last frames.

## Before you publish

- Put the credits the film needs on the end card. [CREDITS.md](CREDITS.md) has the wording.
- End on the same kind of end card as the other films: the title large, "starring ..." under it, on a dark ground for the avatar films (`edit.sh` in [in-my-way](films/in-my-way/film/edit.sh)), or the title worked into the film's own world as in `card()` of the others.
- Deliver two files: the full-quality film and a phone copy of about 15 MB at 720p with the same sound. A 57 MB file would not open on the creator's phone.
- Use made-up brands for anything new.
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
