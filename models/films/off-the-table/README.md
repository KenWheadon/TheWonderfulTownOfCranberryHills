# Off the Table

Business Meh, a giant hairless cat in a suit, is selling his boardroom table. Everything Gold Suit Man puts on the table, he pushes off it, while his assistant takes the minutes: the offer is off the table, the money is off the table, and in the end the table is off the table.

A light preview for notes, not published yet. Watch it here: [off-the-table-preview.mp4](off-the-table-preview.mp4), 1:39 with the end card, 768x432. The full version has not been rendered.

## Set it up

```
python models/tools/setup_film.py off-the-table
cd workspace/off-the-table/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py)
- Script: [SCRIPT.md](SCRIPT.md)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line, the assistant's made by [`voices.py`](film/voices.py)
- Word timings for lip sync: [`words.json`](film/words.json)
- Notes from the build: [`film/README.md`](film/README.md)
- The table, the sign, the pen, the case of money, and the loose parts of Gold Suit Man: [`deal.py`](film/deal.py)
- Motion capture clips (CMU): 77_02, and 07_01 and 88_06 so that the shared cast code loads
- No Poly Haven downloads, and no recorded sound effects: [`mix.py`](film/mix.py) makes every sound and all the music

## Voices

| Character | Lines | Voice |
|---|---|---|
| Business Meh's assistant | `a0` to `a12` | Kokoro `af_river+bf_lily`, speed 0.92, pitch +1.5, `a12` at 0.84. A little lower and slower than her entry in VOICES.md, to match the pitch of her ElevenLabs voice in Business Meh. |
| Business Meh | `m1`, `m13` | his own ElevenLabs recordings from [Business Meh](../business-meh/) |
| Gold Suit Man | `p1` to `p4`, and `pe` and `pg`, one recording cut in two | his own ElevenLabs recordings from [Business Is Good](../business-is-good/) |

The Zebra is in it and does not say a word.

## Credits

On the end card:

- People: MakeHuman (CC0). Zebra and street view: Poly Haven (CC0). Voices: Kokoro and ElevenLabs.
- Motion data from mocap.cs.cmu.edu, created with funding from NSF EIA-0196217.

Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

30 shots, 96 seconds, and an end card of 3 seconds.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | For sale | 3.0 | The boardroom. Business Meh, a giant hairless cat, at one end of a small table. Gold Suit Man at the other. The assistant takes the minutes. "Good morning." |
| S02 | The sign | 2.5 | THIS TABLE FOR SALE. "This table is for sale." |
| S03 | Business is good | 2.5 | The customer: a gold suit, disco glasses, pointed teeth. "Business is good!" Behind him, the Zebra is next. |
| S04 | In other words | 2.1 | The assistant translates. "He would like to buy it." |
| S05 | Business | 2.4 | Business Meh considers it. "Business." |
| S06 | The floor | 2.9 | It goes into the minutes. "Mister Meh has the floor." |
| S07 | An offer | 3.1 | He slides a gold pen across. "There is an offer on the table." |
| S08 | The pen | 5.9 | He looks at the pen. He looks at the man. One paw comes up. He pushes it, slowly, to the edge, and never looks away. Tink. |
| S09 | Off | 2.4 | That is clear enough. She writes it down. "The offer is off the table." |
| S10 | Still good | 2.2 | The smile holds. "Business is good." |
| S11 | Money | 2.7 | THUMP. A gold case full of money, open, at his end. "There is money on the table." |
| S12 | So far | 4.2 | Business Meh wants to push it. It is three feet away. He holds out one limp arm for about an inch, and gives up. "Meh." |
| S13 | So helpful | 2.7 | He is a helpful man. He slides the money the whole way over. "Business is good!" |
| S14 | The money | 2.3 | One push. CRASH. He never looks away. |
| S15 | Off again | 2.6 | Money comes down like snow. "The money is off the table." |
| S16 | Meh | 1.9 | "Meh." |
| S17 | The price | 2.4 | She translates again. "That will cost you an arm." |
| S18 | An arm | 2.9 | He looks at his arm. He looks at the cat. Pop. Behind him, the Zebra looks at his own. |
| S19 | On the table | 2.7 | The arm lands on the table and drums its fingers. Business Meh looks at it. Here comes the paw. |
| S20 | Holding on | 4.6 | It will not let go of the edge. He lifts the fingers with one claw. One. Two. Three. Four. |
| S21 | And a leg | 1.7 | "And a leg." |
| S22 | Payment | 3.0 | A leg. Swat. The other leg. Swat. The other arm. Swat. He is not even looking. |
| S23 | Everything | 3.0 | THUMP. What is left of him lands on the table, very pleased. The chair is empty. "Everything is on the table." |
| S24 | The tablecloth trick | 2.8 | One quick pull. The body goes. The head has not noticed yet. Then it drops. |
| S25 | All he has left | 3.4 | A head on a table. "Business... is good." Behind him, the Zebra, still in his chair, rolls quietly out of the building. |
| S26 | The eyes | 2.0 | His pupils open, all the way. |
| S27 | The edge | 7.6 | He pushes the head, very slowly, to the edge. It stops. He takes his paw away. Nobody breathes. "Business is..." Tap. From the floor: "...good." |
| S28 | The table | 5.6 | One thing is left: the sign. Off it goes. "The table... is off the table." |
| S29 | Where did he go? | 2.4 | He is gone. Something heavy lies down on something expensive. The assistant looks over the edge. |
| S30 | The floor | 6.0 | From above: the pen, the money, two arms, two legs, a gold suit. On top of all of it, curled up around the head, Business Meh is asleep, purring. "Mister Meh has the floor." |
