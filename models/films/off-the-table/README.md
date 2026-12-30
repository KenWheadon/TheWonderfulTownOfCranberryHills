# Off the Table

Business Meh, a giant hairless cat in a suit, is selling a lamp, and the Zebra, whose lamp it is, sends in a negotiator. Every offer stops one foot short of his paws. He will wave his arms about, but he will not reach, so he cries, and what comes out of his face washes the offer off the table. The other side has never seen anyone bargain this hard.

Ken approved this cut as is on Dec 30, 2026, and it needs no larger render. It is the second version, written again from the start after his notes on the first. It is not on the playlist yet. Watch it here: [off-the-table-preview.mp4](off-the-table-preview.mp4), 1:53 with the end card, 768x432.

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
- The offer, the lamp, the name plate, the Zebra's house, the slime running over the edge, and the front garden: [`wash.py`](film/wash.py). The gold case of money: [`deal.py`](film/deal.py)
- Lines cut or joined from older recordings: [`cuts.py`](film/cuts.py)
- Motion capture clips (CMU): 77_02, and 07_01 and 88_06 so that the shared cast code loads
- No Poly Haven downloads, and no recorded sound effects: [`mix.py`](film/mix.py) makes every sound and all the music

## Voices

| Character | Lines | Voice |
|---|---|---|
| Business Meh's assistant | `a0` to `a9` | Kokoro `af_river+bf_lily`, speed 0.92, pitch +1.5. A little lower and slower than her entry in VOICES.md, to match the pitch of her ElevenLabs voice in Business Meh. |
| Business Meh | `m1` to `m12`, `m2o`, and his crying `m5a`, `m5b` | his own ElevenLabs recordings from [Business Meh](../business-meh/); `m2o`, `m5a` and `m5b` are pieces of them |
| Gold Suit Man | `p1` to `p4` | his own ElevenLabs recordings from [Business Is Good](../business-is-good/) |
| The Zebra | `z4`, `z14`, `z21`, `zl`, `zh` | his own ElevenLabs recordings from [Nobody in My House](../nobody-in-my-house/). "That's my lamp" and "Where's my house?" are each put together from "That's my house" and "Where's my lamp?" |

## Credits

On the end card:

- People: MakeHuman (CC0). Zebra and street view: Poly Haven (CC0). Voices: Kokoro and ElevenLabs.
- Motion data from mocap.cs.cmu.edu, created with funding from NSF EIA-0196217.

Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

34 shots, 110 seconds, and an end card of 3 seconds.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | Good morning | 4.2 | A boardroom. Business Meh, a giant hairless cat in a suit, is explaining something to nobody in particular, with his arms. His assistant has a lamp. "Good morning, Business Meh." "Business." |
| S02 | For sale | 1.7 | The lamp on the table. It has a price tag: FOR SALE. |
| S03 | Anybody with a lamp | 2.9 | The Zebra, in from the street. "You see anybody with a lamp?" |
| S04 | It is for sale | 2.95 | The lamp could not be easier to see. Nobody moves. "It's for sale." |
| S05 | That is my lamp | 2.1 | "That's my lamp." |
| S06 | Then make an offer | 2.3 | "Then make an offer." |
| S07 | Business is good | 3.1 | The Zebra steps aside, and Gold Suit Man rolls in on the best chair. "BUSINESS IS GOOD!" |
| S08 | The negotiator | 2.9 | He puts down a name plate: NEGOTIATOR, for the Zebra. "The Zebra has a negotiator." |
| S09 | The two sides | 3.4 | The two sides open. "Business." "Business is good." |
| S10 | An offer on the table | 3.4 | An offer slides down the table and stops one foot in front of him: $20. "There is an offer on the table." |
| S11 | Ooh | 2.0 | He is delighted. "Ooh!" His arms go up. |
| S12 | One foot | 4.2 | DISTANCE TO OFFER: 1 FOOT. One arm comes up by about an inch, hangs there and gives up. "Aaah... it's so FAR!" |
| S13 | His eyes | 2.6 | His enormous crusty eyes fill up. His lip goes. |
| S14 | He cries | 5.3 | He sobs. Snot reaches the table in strings, a booger bubble grows as big as his head and bursts, and the slime starts to spread, past the offer. |
| S15 | Off the table | 4.8 | The slime picks up the offer, carries it to the edge and pours it over. "The offer is off the table." |
| S16 | A hard bargainer | 3.3 | The other side has never seen anyone bargain this hard. They look at each other. "Business... is good." |
| S17 | Money on the table | 3.05 | A gold case full of money slides in and stops in the same place. "There is money on the table." |
| S18 | Arms | 3.75 | His arms go everywhere except towards the money. "And I have ARMS... but I don't WANNA!" |
| S19 | The money goes | 4.8 | More comes out than last time. It runs over the edge like a waterfall and takes the money with it, case and all. |
| S20 | The money is off | 2.7 | His assistant is wearing some of it. The lamp is fine. "The money is off the table." |
| S21 | One thing left | 2.2 | Gold Suit Man looks at the Zebra. The Zebra knows what this means. |
| S22 | A house on the table | 3.6 | The Zebra's house lands on the table, lights on. "There is a house on the table." |
| S23 | That is my house | 2.1 | "That's my house." |
| S24 | Another zip code | 2.8 | DISTANCE TO HOUSE: 1 FOOT, 4 INCHES. "It's in another ZIP CODE!" |
| S25 | Everything comes out | 2.8 | Then it all comes out at once, from both eyes and both nostrils. |
| S26 | The flood | 3.6 | The slime takes the room. Everybody slides away in their chairs, and the house goes over the edge. "Business is good!" |
| S27 | Back on the table | 3.6 | Silence. The slime is up to the table now. And here comes the offer. "The offer is back on the table." |
| S28 | Like a ship | 3.6 | Then the money. Then the house, like a ship coming in. |
| S29 | Directly in his hands | 3.0 | It all bumps into his paws. The crying stops, as if switched off. "Business." |
| S30 | Thank goodness | 3.1 | The deal is done. The assistant floats over with the lamp. "Oh, thank goodness." |
| S31 | Negotiating | 3.7 | He explains it to everybody, with his arms. "And THAT... is called negotiating." |
| S32 | Home | 4.3 | The Zebra comes home with his lamp. He is very happy. He puts out a hand for the front door. |
| S33 | A bare rectangle | 2.5 | The path, the letter box, the front steps, the doormat, and a bare rectangle. |
| S34 | Where is my house | 3.3 | He turns to us, with his lamp. "Where's my house?" |
