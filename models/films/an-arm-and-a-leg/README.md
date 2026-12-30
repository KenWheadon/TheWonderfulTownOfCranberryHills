# An Arm and a Leg

Nelson next door would like to eat Pancake Man, and is very polite about it. Only one thing stops him: Pancake Man is a person, because he has a mortgage. Then Gold Suit Man starts to play with the interest rate, and business is good.

Not on the playlist yet. This is the first finished cut. Watch it here: [an-arm-and-a-leg.mp4](an-arm-and-a-leg.mp4), 1:34, 960x540.

## Set it up

```
python models/tools/setup_film.py an-arm-and-a-leg
cd workspace/an-arm-and-a-leg/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py), one function per shot in [`mortgage_acts.py`](film/mortgage_acts.py)
- Script: [SCRIPT.md](SCRIPT.md)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line
- Word timings for lip sync: [`words.json`](film/words.json)
- Notes from the build: [`film/README.md`](film/README.md)
- The house that goes up, sinks and flips, the rate board, the spatula, the water and Nelson's table: [`mortgage.py`](film/mortgage.py)
- Motion capture clips (CMU): 09_01, 17_08, 49_02, 77_02
- No Poly Haven assets: the whole set is made in code
- No recorded sound effects: [`mix.py`](film/mix.py) makes every sound and all the music

## Voices

| Character | Lines | Voice |
|---|---|---|
| Pancake Man | `p1` to `p9`, `pa` | His own recordings from [Short Stack](../short-stack/) (ElevenLabs, George, `O9Nfm6ANLL7Jj3qDdBKR`), cut again by [`cutvo.py`](film/cutvo.py) |
| Gold Suit Man | `g1` to `g6` | His own recordings from [Business Is Good](../business-is-good/) (ElevenLabs, Money Mike, `0CMJAmlZa2gMxKuJObfG`), cut again |
| Nelson | `n1` to `n5` | A stand-in: Kokoro, half `af_nova`, half `af_river`, speed .94, pitch -1. In Loose Change he has an ElevenLabs voice |

## Credits

On the end card:

- Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.
- People: MakeHuman (CC0).

Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

28 shots.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | Home | 4.4 | A little blue house. Pancake Man steps out with his morning coffee. Next door, Nelson sits politely at an empty plate. |
| S02 | The fork | 4.0 | A fork comes over the fence and tests him. "Excuse me? Are you... EATING me?" |
| S03 | A person | 3.6 | "I'm a PERSON! I have a MORTGAGE!" He points at the proof. |
| S04 | Fair enough | 2.6 | Nelson lowers the fork. "Oh. Sorry." |
| S05 | The rate | 3.4 | Gold Suit Man runs in and spins the board. "BUSINESS IS GOOD!" 4% becomes 9%. |
| S06 | Up | 3.8 | Pancake Man takes hold of his own door knob. The house goes up with the rate, and so does he. |
| S07 | Very up | 2.8 | From above: his feet, the coffee going down, the garden the size of a tablecloth. |
| S08 | The neighbour | 2.6 | Nelson looks up and puts the syrup on the table. "Rates went up." |
| S09 | Business | 3.2 | "Business... is good." He flips the board with one finger. 0%. |
| S10 | Down | 3.2 | The house comes down, through the lawn, into a great deal of water. Only the chimney is left. |
| S11 | Underwater | 2.9 | Nelson, soaked, a mackerel on his plate and a candle on the table. "Now he's underwater." |
| S12 | Breakfast | 4.0 | The kitchen, full of water. He tries to finish his coffee. "FISH! I'm covered in FISH!" |
| S13 | The spatula | 3.0 | Gold Suit Man slides a spatula the size of a drawbridge under the house. "Business is GOOD!" |
| S14 | He knows that sound | 2.4 | Something flat and shiny passes the kitchen window. A pancake knows what that is. "Oh no." |
| S15 | The flip | 3.4 | The house is flipped, end over end, out of the pond. |
| S16 | Inside the flip | 3.0 | The same thing from the kitchen. He goes round, the wall goes round, the fish go round. |
| S17 | Golden side up | 2.4 | It lands on its roof, neatly, in its own hole. |
| S18 | The spine | 3.0 | He leans out of the upside-down door. "THAT WAS MY SPINE!" |
| S19 | What they do | 2.6 | Nelson pours himself a glass of wine by candlelight. "They flip houses." |
| S20 | For sale | 3.2 | He hammers in a sign. FOR SALE. AN ARM AND A LEG. "Who wants it NOW?!" |
| S21 | A fair price | 3.0 | Gold Suit Man reads the price. "Business is good!" He takes off his arm. |
| S22 | Sold | 4.2 | He pays in full and hops up to his new front door, one arm and one leg lighter. He is made of ham. |
| S23 | Paperwork | 2.2 | Nelson has been following this. He ties on a napkin. |
| S24 | Free | 3.0 | Pancake Man, hugging an arm and a leg. No mortgage. "Oh my GOD!" Behind him a fork comes up like the sun. |
| S25 | A person? | 4.0 | The fork taps him. "I'm a PERSON! I have a..." He looks for it. |
| S26 | The mortgage | 3.0 | There it goes. Gold Suit Man waves from the upside-down door with the arm he has left. "Business is good." |
| S27 | It comes with ham | 4.8 | "Mm. ...Oh no." Nelson's table is laid for a wedding. "Ooh. It comes with ham." |
| S28 | Business is good | 2.2 | The arm agrees. Thumbs up. End. |
