# Market Price

Shrimp Detective was gone for one night. The police have hidden, a noodle costs four thousand dollars, and it turns out that everybody he ever shot was guilty. He has one bullet, four hundred crimes, and the noisy man.

It is part 3, the end of the noise complaint story, and starts where [Root Cause](../root-cause/) stops. Not on the playlist yet. Watch it here: [market-price.mp4](market-price.mp4), 2:06, 768x432.

## Set it up

```
python models/tools/setup_film.py market-price
cd workspace/market-price/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Every line and voice setting: [`lines.py`](film/lines.py). Voice recordings: [`vo/`](vo/), one file per line
- Word timings for lip sync: [`words.json`](film/words.json)
- Notes from the build: [`film/README.md`](film/README.md)
- The burning street, price board, crime chart, the coat full of spaghetti, the dial, the shock wave and the spaghetti rain: [`market.py`](film/market.py)
- The burglars, a noodle slurped out of a hand (`snatch`) and beads of sweat (`sweat`): [`hunt.py`](film/hunt.py)
- Motion capture clips (CMU): 16_15, 37_01, 77_02, 88_06
- Poly Haven assets: the same as [Noise Complaint](../noise-complaint/README.md), and `setup_film.py` gets them
- No recorded sound effects: [`sound.py`](film/sound.py) and [`mix.py`](film/mix.py) make every sound and all the music

## Voices

All recorded [with Kokoro](../../VOICES.md#record-a-new-line) by [`voices.py`](film/voices.py). Lift raises only the pitch, and song makes the melody of the sentence wider.

| Character | Lines | Kokoro voice | Speed | Pitch | Lift | Song |
|---|---|---|---|---|---|---|
| Shrimp Detective | `v1`, `v2`, `s1`, `s2`, `s3`, `s4`, `s5`, `s6`, `s7`, `s9`, `v3`, `v4`, `s10`, `s11`, `s12` | `am_michael` | 0.9 | -1 | 0 | 1 |
| First officer | `k1`, `k2`, `k3` | `am_eric` | 1.12 | 1 | 3 | 1.25 |
| Second officer | `j1` | `af_sky+bf_lily` | 1.05 | 0 | 2.5 | 1.25 |
| The noisy man | `n1`, `n2`, `n3`, `n4` | `am_puck+am_fenrir` | 0.95 | 1 | 1.5 | 1.2 |
| Burglar | `g1`, `g2`, `g3` | `am_puck` | 1.05 | 1.5 | 0 | 1.15 |
| Second burglar | `w1`, `w2` | `am_adam` | 1.02 | -1 | 0 | 1.15 |
| The man in the coat | `d1`, `d2`, `d3` | `am_echo` | 0.92 | -1.5 | 0 | 1.2 |
| Chief Eel | `e1`, `e3`, `e4`, `e5`, `e6`, `e7`, `e8` | `am_michael+am_onyx` | 0.98 | 2 | 0 | 1.2 |

Shrimp Detective has the tone from [`voices-kokoro.json`](../../voices-kokoro.json) on top. He sounds different in Noise Complaint, which has the older recordings.

## Credits

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The last shot has this line. Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

41 shots.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | A different city | 4.6 | He walks back into town. Everything that can burn is burning. Burglars run past him in both directions. "I came back... to a different city." |
| S02 | Give me your sack | 6.4 | Two burglars rob each other. "Give me your sack!" "No, give me YOUR sack!" They swap sacks. "Pleasure." "Likewise." |
| S03 | The law was gone | 4.0 | The menu board outside the oyster bar. SPAGHETTI. $4, crossed out. $40, crossed out. $400, crossed out. $4,000 A NOODLE. "The law was gone. So was the spaghetti." |
| S04 | Per noodle | 2.2 | He reads it twice. "That's per noodle." |
| S05 | Psst | 3.6 | A man in a doorway. "Psst." He opens his coat. It is lined with spaghetti, one noodle at a time, with price tags. "Spaghetti?" |
| S06 | How much | 4.3 | "How much?" "How much have you got?" |
| S07 | The button | 3.4 | His pocket: lint, a button. "I'll take the button." |
| S08 | One night | 3.5 | The chief, on his feet. "One night! You were gone ONE NIGHT!" |
| S09 | Coincidence | 2.6 | He studies the chart behind the chief: CRIME, straight up, from the day that SHRIMP LEAVES. He has the noodle that he paid for with the button. "Could be a coincidence." |
| S10 | They did it | 1.8 | "We checked everybody you ever shot..." |
| S11 | The noodle | 3.7 | While the chief talks, he slurps it down. All of it. "...They did it. All of them." |
| S12 | The mime | 1.4 | "The mime?" |
| S13 | Arson | 1.2 | "Arson." |
| S14 | The librarian | 1.6 | "The librarian?" |
| S15 | Guns | 1.2 | "Guns." |
| S16 | The bread | 1.9 | "The man with the bread?" |
| S17 | Just bread | 3.5 | A long look. "No. That was just bread." |
| S18 | Fed the city | 3.2 | "And the spaghetti fed the whole city." |
| S19 | You ate them | 1.8 | He thinks about where the spaghetti came from. "You ATE them?" |
| S20 | We do not talk about it | 2.4 | The chief looks at the wall. "We don't talk about it." |
| S21 | Still going | 2.6 | The noisy man. He has not stopped. He has not even slowed down. "WOOHOO! LOUDER!" |
| S22 | Stay back | 2.8 | The two cops, back to back, surrounded. They still have the noodle. "Stay back! I've got a noodle!" |
| S23 | Yummy | 3.3 | The burglar looks at the noodle. He leans in and slurps it out of the policeman's hand. "Yummy!" Now they have nothing. |
| S24 | Did you get the bullets | 2.9 | "Shrimp Detective! Did you get the bullets?" |
| S25 | One | 1.7 | "One." |
| S26 | Who won | 2.7 | "One?" "WHO WON?" |
| S27 | And him | 4.9 | One detective, one bullet, a street full of crime, and a wall of loudspeakers. "One bullet. Four hundred crimes. And him." |
| S28 | An idea | 2.9 | He looks at the gun. He looks at the microphone. "Then I had an idea." |
| S29 | Is it the noise | 3.3 | He walks up on the stage. The noisy man stops. For the first time tonight it is quiet. "Oh, hi. Is it the noise?" |
| S30 | How loud does it go | 2.5 | "How loud does it go?" |
| S31 | Nobody ever asked | 4.3 | The smile goes. He knows what is coming. The camera goes in on his face until there is nothing left but horror. "Nobody's ever... asked me that." |
| S32 | Please do not | 3.0 | A big black knob. QUIET? OK. LOUD. LOUDER. He turns it past all of them, to the place in red: PLEASE DON'T. |
| S33 | There has been a complaint | 4.2 | He puts the gun up to the microphone. "There's been... a noise complaint." |
| S34 | Bang | 1.5 | BANG. Into the microphone. With everything turned up to PLEASE DON'T. |
| S35 | The loudest bang there is | 2.6 | The bang comes out of every loudspeaker at once. It goes down the street like weather. Every burglar it meets is spaghetti. |
| S36 | Everywhere | 1.9 | Two men robbing each other. Then two plates of spaghetti robbing each other. |
| S37 | The whole city | 4.6 | From the hill. The bang rolls out over the whole city. The fires go out, one after another, like candles. Then it starts to rain. It is not rain. |
| S38 | It rained | 4.2 | Silence. Spaghetti comes down softly on the street, on two plates of spaghetti, on a man with no eyebrows left to raise. |
| S39 | A little loud | 3.3 | He thinks about it. "That was... a little loud." |
| S40 | Shhh | 3.2 | "Shhh." It says so on the shirt. The end. |
| S41 | The end card | 5.0 | The title, written in spaghetti on a checked tablecloth. |
