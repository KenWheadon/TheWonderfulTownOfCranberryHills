# Melikoi, Also a Detective, a commercial

Twenty-two seconds in an office that is a shrine to somebody else. Melikoi solves every case the same day, because he did it, with his eyes. A handbag, then a missing husband. Then he leans on his statue of Shrimp Detective.

One of the three commercials for Shrimp Detective Volume 3, with [Doreen's Diner](../doreens-diner/) and [Sole Mates Shoes](../sole-mates-shoes/). The business is one of those that advertise in Volume 1. **Volume 3 has no cover yet**, so the book in the last picture wears the draft title page of the [rough book](../../manga/VOLUME-3.md). The storyboard was approved on Dec 29, 2026, and the finished film on Dec 30: "absolute gold". How to make the next one, with [what these three taught us](../../../COMMERCIAL-GUIDE.md#what-the-three-volume-3-ads-added): [the commercial guide](../../../COMMERCIAL-GUIDE.md).

Watch it here: [melikoi-commercial.mp4](melikoi-commercial.mp4), 0:22, 1280x720. It is not published yet.

## Set it up

```
python models/tools/setup_film.py melikoi-also-a-detective
cd workspace/melikoi-also-a-detective/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots_mel.py`](film/shots_mel.py)
- Storyboard: [storyboard.jpg](storyboard.jpg), with the pictures and times of the finished film
- Voice recordings: [`vo/`](vo/), one file per line, and [`src/`](src/), the ElevenLabs recordings they were cut from
- Word timings: [`words.json`](film/words.json)
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clip (CMU): 77_02 for standing

The mix uses no sound files. The spy jingle on a twanging guitar, the zaps, the slumps, the creak of the statue and the shot are all made in [`mix3.py`](film/mix3.py) and [`score_mel.py`](film/score_mel.py). Its levels are checked, and two speech recognisers understand every line in it, but nobody had listened to it when it was put here.

## Lore

- Melikoi's jealousy, his office full of pictures and the price tag on his hat are from [Served Cold](../served-cold/). His eye beams turn things into spaghetti.
- The ad's words come from his print ad in Volume 1: every case solved same day, and it is usually him.
- Shrimp Detective's entrance: he is the statue on the plinth, in the first shot already. The plaque says HIM. He holds quite still until "Way cooler!"
- "Identity theft. Case closed. Same day." is his last line. He takes the seller's own promise with him.
- What lands on the spaghetti: Melikoi's hat, price tag and all. It is the first commercial where the seller is a regular.

The words are drafts by Claude for Ken to change.

## Voices

| Line | Who | Words | Voice |
|---|---|---|---|
| `m1` | Melikoi | Melikoi! Also a detective! | ElevenLabs |
| `m2` | Melikoi | Every case solved! Same day! | ElevenLabs |
| `m3` | Melikoi | It was me! | ElevenLabs |
| `m4` | Melikoi | Missing husband? | ElevenLabs |
| `m5` | Melikoi | Found him! | ElevenLabs |
| `m6` | Melikoi | Same hat! Same coat! Way cooler! | ElevenLabs |
| `s1` | Shrimp Detective | Identity theft. Case closed. Same day. | ElevenLabs |

Both have their own ElevenLabs voices: Melikoi is Edward, Shrimp Detective is Vane. Each recorded his lines for all three Volume 3 commercials in one go (`src/`), and [`vo3.py`](film/vo3.py) cuts them at the pauses. The prompts, model `eleven_v4`, one take each:

- Melikoi: `[shouting, TV salesman] Melikoi! Also a detective! [long pause] [shouting, fast] Every case solved! Same day! [long pause] [proud, shouting] It was me! [long pause] [shouting] Missing husband? [long pause] [delighted] Found him! [long pause] [bragging] Same hat! [pause] Same coat! [pause] Way cooler! [long pause] [quiet, thoughtful, a little pleased] They do fit, though.`
- Shrimp Detective: `[dry, tired, deadpan] Identity theft. Case closed. Same day. [long pause] I ordered spaghetti. [pause] Yesterday. [pause] That's a crime. [long pause] Matchmaking is a crime.`

## Credits

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The end card has this line. The words on the picture are set in Luckiest Guy (Apache 2.0, [licence](../../licenses/font-luckiestguy-Apache-2.0.txt)). `film/cover-3.png` is the draft title page of Volume 3, which is all rights reserved like the book. Everything else is in [CREDITS.md](../../CREDITS.md).
