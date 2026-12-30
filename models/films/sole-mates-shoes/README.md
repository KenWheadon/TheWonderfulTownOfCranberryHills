# Sole Mates Shoes, a commercial

Twenty-one seconds in a shop that sells every shoe single. The other one belongs to a stranger, and the salesman, who cries on everybody, is sure that you are meant for each other. Pig Man gets Granny. Shrimp Detective gets Melikoi.

One of the three commercials for Shrimp Detective Volume 3, with [Melikoi, Also a Detective](../melikoi-also-a-detective/) and [Doreen's Diner](../doreens-diner/). The business is one of those that advertise in Volume 1. **Volume 3 has no cover yet**, so the book in the last picture wears the draft title page of the [rough book](../../manga/VOLUME-3.md). The storyboard was approved on Dec 29, 2026, and the finished film on Dec 30: "absolute gold". How to make the next one, with [what these three taught us](../../../COMMERCIAL-GUIDE.md#what-the-three-volume-3-ads-added): [the commercial guide](../../../COMMERCIAL-GUIDE.md).

Watch it here: [sole-mates-commercial.mp4](sole-mates-commercial.mp4), 0:21, 1280x720. It is not published yet.

## Set it up

```
python models/tools/setup_film.py sole-mates-shoes
cd workspace/sole-mates-shoes/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots_sho.py`](film/shots_sho.py)
- Storyboard: [storyboard.jpg](storyboard.jpg), with the pictures and times of the finished film
- Voice recordings: [`vo/`](vo/), one file per line, and [`src/`](src/), the ElevenLabs recordings they were cut from
- Word timings: [`words.json`](film/words.json)
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clip (CMU): 77_02 for standing

The mix uses no sound files. The waltz for a music box and a crying violin, the shoeboxes, the hops, the thuds, the curtains, the shot and the zap are all made in [`mix3.py`](film/mix3.py) and [`score_sho.py`](film/score_sho.py). Its levels are checked, and two speech recognisers understand every line in it, but nobody had listened to it when it was put here.

## Lore

- The shop comes from its print ad in Volume 1. The salesman is new: a pink suit, a heart in the buttonhole, and tears.
- Pig Man and Granny have one red shoe each and are tied for life.
- Shrimp Detective's entrance: he is behind one of the two curtains, as the prize. Melikoi is behind the other, in the matching shoe.
- The bullet and the eye beams arrive together, so the salesman is a double portion. It is the only thing the two have ever agreed on.
- "Matchmaking is a crime." is Shrimp Detective's last line, but Melikoi gets one more: "They do fit, though."
- What lands on the spaghetti: his heart.

The words are drafts by Claude for Ken to change.

## Voices

| Line | Who | Words | Voice |
|---|---|---|---|
| `v1` | The salesman | Sole Mates Shoes! | Kokoro |
| `v2` | The salesman | Every shoe sold single! | Kokoro |
| `v3` | The salesman | A perfect match! | Kokoro |
| `v4` | The salesman | Tied for life! | Kokoro |
| `v5` | The salesman | And your sole mate is HIM! | Kokoro |
| `s3` | Shrimp Detective | Matchmaking is a crime. | ElevenLabs |
| `m7` | Melikoi | They do fit, though. | ElevenLabs |

The salesman is `am_michael` .6 + `bm_fable` .4, higher and with a wobble in it (`weep()` in [`vo3.py`](film/vo3.py)). Shrimp Detective is Vane and Melikoi is Edward, their own ElevenLabs voices, cut from one recording each (`src/`). The prompts, model `eleven_v4`, one take each:

- Shrimp Detective: `[dry, tired, deadpan] Identity theft. Case closed. Same day. [long pause] I ordered spaghetti. [pause] Yesterday. [pause] That's a crime. [long pause] Matchmaking is a crime.`
- Melikoi: `[shouting, TV salesman] Melikoi! Also a detective! [long pause] [shouting, fast] Every case solved! Same day! [long pause] [proud, shouting] It was me! [long pause] [shouting] Missing husband? [long pause] [delighted] Found him! [long pause] [bragging] Same hat! [pause] Same coat! [pause] Way cooler! [long pause] [quiet, thoughtful, a little pleased] They do fit, though.`

## Credits

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The end card has this line. The words on the picture are set in Luckiest Guy (Apache 2.0, [licence](../../licenses/font-luckiestguy-Apache-2.0.txt)). `film/cover-3.png` is the draft title page of Volume 3, which is all rights reserved like the book. Everything else is in [CREDITS.md](../../CREDITS.md).
