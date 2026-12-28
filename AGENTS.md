# For AI assistants

This repository holds the Cranberry Hills films, their code, the wiki and the Shrimp Detective manga. Pull `main` before you start, and again before you say that something is missing or cannot be done: the guides change often.

| Before you | Read |
|---|---|
| Come up with an episode, write a script or judge an idea | [STORY-GUIDE.md](STORY-GUIDE.md) |
| Make or change a film | [models/AGENTS.md](models/AGENTS.md). For Mr. Finley, Dry Eye Eel and the Tracksuit Crab also [models/AVATAR-FILMS.md](models/AVATAR-FILMS.md) |
| Record a voice line | [models/VOICES.md](models/VOICES.md#record-a-new-line) |
| Work on the manga | [models/manga/README.md](models/manga/README.md) |
| Write about a character or an episode | [wiki/README.md](wiki/README.md) and [sources/scripts.md](sources/scripts.md) |

**Voices: Kokoro for most characters, ElevenLabs for the ones who had it.** Record background, minor and new characters with [Kokoro](https://github.com/thewh1teagle/kokoro-onnx), which is free and runs locally. A character who has an ElevenLabs voice in [`models/voices.json`](models/voices.json) uses that voice again when ElevenLabs is connected and has credits left: check first with `record_line.py --elevenlabs-check`, and if it says no, use Kokoro for that character and say so in your report. Never make an account or buy credits. See [models/VOICES.md](models/VOICES.md).

**The shrimp in the trench coat is called Shrimp Detective**, never "Detective Shrimp". This goes for covers, titles, credits, notes and what other characters call him. "Shrimp" is fine for short, and his own lines stay as they are: "The name's Shrimp. I'm a detective." The rule is for him only. Two recordings from before the rule still say it the other way round: Melikoi in Served Cold (S17) and a cop in Noise Complaint (S36).

If something stops you, tell the person you work for at once, in plain words, with what would fix it.
