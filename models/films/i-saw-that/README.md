# I Saw That

Eye Witness orders one large pepperoni at Tony's Pizza, where the kitchen is open and he can see everything. The cook spits on the dough. "I saw that!" So the cook makes it again, and it lands in a mud puddle. "I saw that!" Then he fishes the first one back out of the trash, and something in the trash can looks out. "I SAW THAT!" So the cook has him turn around and face the window. Behind his back, a raccoon kneads his dough. Pig Man, next in line, orders a large with everything on it, gets the whole trash can tipped onto the counter, and asks for extra spit.

Ken approved this cut as is on Dec 29, 2026. It is not on the playlist yet. Watch it here: [i-saw-that-draft.mp4](i-saw-that-draft.mp4), 1:20, 768x432.

## Set it up

```
python models/tools/setup_film.py i-saw-that
cd workspace/i-saw-that/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line
- Word timings for lip sync: [`words.json`](film/words.json)
- Notes from the build: [`film/README.md`](film/README.md)
- Tony's Pizza, the cook, the dough, the trash can and the raccoon: [`pizza.py`](film/pizza.py)
- Motion capture clips (CMU): 16_15, 37_01, 77_02, 88_06
- Poly Haven: the same list as Fresh Pasta. This draft was rendered without them: the tiles, brick and sky are plain stand-ins, because the downloads were blocked where it was made.

The mix uses no sound files. Every sound is made in [`mix.py`](film/mix.py): the shop's hum and the oven, dough slaps, spit, mud, the steel trash can, the raccoon, a rising chord for each "I saw that!", and a short plucked tune in C major.

## Lore

- Eye Witness is the man with an eye for a head (Second Opinion, Angel Hair). Each "I saw that!" is louder, closer, and his pupil is smaller.
- Pig Man is the same Pig Man as in No Standing and the others.
- Manhole Man ordered "one large pepperoni" in Pizza Grate (ep. 5). Eye Witness orders the same thing here.
- New in this film: Tony's Pizza, its cook (paper hat, big mustache), and the raccoon that lives in Tony's trash can.

## Voices

Eye Witness and Pig Man are ElevenLabs, with their voices from [voices.json](../../voices.json), model `eleven_v4`. The cook is new, so he is [Kokoro](../../VOICES.md#record-a-new-line): `am_fenrir+am_onyx`, speed .86, pitch -1.

| Line | Who | Words | ElevenLabs prompt |
|---|---|---|---|
| `e1` | Eye Witness | One large pepperoni, please. | `[nervous, polite] One large pepperoni, please.` |
| `e2` | Eye Witness | I saw that! | `[startled, pointing] I saw that!` |
| `e3` | Eye Witness | I saw that! | `[upset, louder] I saw that!` |
| `e4` | Eye Witness | I SAW THAT! | `[shrieking, horrified] I SAW THAT!` |
| `e6` | Eye Witness | I saw that. | `[quietly, matter-of-fact] I saw that.` |
| `e7` | Eye Witness | I saw... everything. | `[slow, nervous whisper] I saw... everything.` |
| `p1` | Pig Man | One large. Everything on it. | `[cheerful, hungry] One large. Everything on it.` |
| `p2` | Pig Man | Could I get extra spit? | `[delighted, hopeful] Could I get extra spit?` |
| `c1` to `c9` | The cook | One large pepperoni. / Okay, okay. I'll do it again. / Jeez. No spitting, apparently. / This guy doesn't like my spit. / Oh, jeez. This guy really doesn't like dirt and mud in his pizza. / Fine. No trash pizza for him. / Turn around. / You're facing the window. / Next. | Kokoro |

## Credits

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The end card of the draft has this line. Everything else is in [CREDITS.md](../../CREDITS.md).
