# Doreen's Diner, a commercial

Twenty-one seconds at Doreen's counter. The honey is fresh, straight from the waitress, and it comes out of her hair. The food is slow and the service is slower. One customer has cobwebs. He ordered spaghetti, yesterday, and he gets it.

One of the three commercials for Shrimp Detective Volume 3, with [Melikoi, Also a Detective](../melikoi-also-a-detective/) and [Sole Mates Shoes](../sole-mates-shoes/). The business is one of those that advertise in Volume 1. **Volume 3 has no cover yet**, so the book in the last picture wears the draft title page of the [rough book](../../manga/VOLUME-3.md). The storyboard was approved on Dec 29, 2026, and the finished film on Dec 30: "absolute gold". How to make the next one, with [what these three taught us](../../../COMMERCIAL-GUIDE.md#what-the-three-volume-3-ads-added): [the commercial guide](../../../COMMERCIAL-GUIDE.md).

Watch it here: [doreens-diner-commercial.mp4](doreens-diner-commercial.mp4), 0:21, 1280x720. It is not published yet.

## Set it up

```
python models/tools/setup_film.py doreens-diner
cd workspace/doreens-diner/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots_din.py`](film/shots_din.py)
- Storyboard: [storyboard.jpg](storyboard.jpg), with the pictures and times of the finished film
- Voice recordings: [`vo/`](vo/), one file per line, and [`src/`](src/), the ElevenLabs recordings they were cut from
- Word timings: [`words.json`](film/words.json)
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clip (CMU): 77_02 for standing

The mix uses no sound files. The slow tune on the diner's radio, the bees, the honey, the zap, the slump and the bell are all made in [`mix3.py`](film/mix3.py) and [`score_din.py`](film/score_din.py). Its levels are checked, and two speech recognisers understand every line in it, but nobody had listened to it when it was put here.

## Lore

- Doreen, her beehive with real bees in it and the diner are from [Lunch Ends at Two](../lunch-ends-at-two/). The words come from her print ad in Volume 1.
- It is turned round: this time Shrimp Detective is the spaghetti. The cook in the hatch is Melikoi, in a paper hat with the price tag still on it, and he can be seen behind Doreen in the first shot.
- Shrimp Detective's entrance: he is the customer the camera flies past in the first shot, and the one behind the menu.
- Doreen does not look up. "Order up." is the last word, and it is hers.
- What lands on the spaghetti: his own hat. On the last picture a blue hand reaches for it.
- The camera is in a hurry and Doreen is not. She is the only seller so far who does not shout.

The words are drafts by Claude for Ken to change.

## Voices

| Line | Who | Words | Voice |
|---|---|---|---|
| `d1` | Doreen | Doreen's Diner. | Kokoro |
| `d2` | Doreen | Fresh honey. Straight from the waitress. | Kokoro |
| `d3` | Doreen | Bees included. | Kokoro |
| `d4` | Doreen | Slow food. Slower service. | Kokoro |
| `s2` | Shrimp Detective | I ordered spaghetti. Yesterday. That's a crime. | ElevenLabs |
| `d5` | Doreen | One spaghetti. | Kokoro |
| `d6` | Doreen | Order up. | Kokoro |

Doreen is `af_sarah+af_kore`, one semitone down, her own Kokoro voice from Lunch Ends at Two. Shrimp Detective is Vane, his ElevenLabs voice. [`vo3.py`](film/vo3.py) makes and cuts all the lines. The prompts, model `eleven_v4`, one take each:

- Shrimp Detective: `[dry, tired, deadpan] Identity theft. Case closed. Same day. [long pause] I ordered spaghetti. [pause] Yesterday. [pause] That's a crime. [long pause] Matchmaking is a crime.`

## Credits

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The end card has this line. The words on the picture are set in Luckiest Guy (Apache 2.0, [licence](../../licenses/font-luckiestguy-Apache-2.0.txt)). `film/cover-3.png` is the draft title page of Volume 3, which is all rights reserved like the book. Everything else is in [CREDITS.md](../../CREDITS.md).
