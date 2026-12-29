# Market Price

Shrimp Detective was gone for one night. Crime is everywhere, a noodle costs four thousand dollars, and it turns out that everybody he ever shot was guilty. He has one bullet, four hundred crimes, and the noisy man.

It is part 3, the end of the noise complaint story, and starts where [Root Cause](../root-cause/) stops. Not on the playlist yet. Watch it here: [market-price.mp4](market-price.mp4), 2:28, 768x432.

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
- The burglars: [`hunt.py`](film/hunt.py)
- Motion capture clips (CMU): 16_15, 37_01, 77_02, 88_06
- Poly Haven assets: the same as [Noise Complaint](../noise-complaint/README.md), and `setup_film.py` gets them
- No recorded sound effects: [`sound.py`](film/sound.py) and [`mix.py`](film/mix.py) make every sound and all the music

## Voices

All recorded [with Kokoro](../../VOICES.md#record-a-new-line) by [`voices.py`](film/voices.py). Lift raises only the pitch, and song makes the melody of the sentence wider.

| Character | Lines | Kokoro voice | Speed | Pitch | Lift | Song |
|---|---|---|---|---|---|---|
| Shrimp Detective | `v1`, `v2`, `s1`, `s2`, `s3`, `s4`, `s5`, `s6`, `s7`, `s8`, `s9`, `v3`, `v4`, `s10`, `s11`, `s12`, `v5`, `s13` | `am_michael` | 0.9 | -1 | 0 | 1 |
| First officer | `k1`, `k2`, `k3` | `am_eric` | 1.12 | 1 | 3 | 1.25 |
| Second officer | `j1`, `j2` | `af_sky+bf_lily` | 1.05 | 0 | 2.5 | 1.25 |
| The noisy man | `n1`, `n2`, `n3`, `n4` | `am_puck+am_fenrir` | 0.95 | 1 | 1.5 | 1.2 |
| Burglar | `g1`, `g2` | `am_puck` | 1.05 | 1.5 | 0 | 1.15 |
| Second burglar | `w1`, `w2` | `am_adam` | 1.02 | -1 | 0 | 1.15 |
| The man in the coat | `d1`, `d2`, `d3` | `am_echo` | 0.92 | -1.5 | 0 | 1.2 |
| Chief Eel | `e1`, `e2`, `e3`, `e4`, `e5`, `e6`, `e7`, `e8`, `e9`, `e10`, `e11` | `am_michael+am_onyx` | 0.98 | 2 | 0 | 1.2 |

Shrimp Detective has the tone from [`voices-kokoro.json`](../../voices-kokoro.json) on top. He sounds different in Noise Complaint, which has the older recordings.

## Credits

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The last shot has this line. Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

47 shots.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | A different city | 4.6 | He walks back into town. Everything that can burn is burning. Burglars run past him in both directions. "I came back... to a different city." |
| S02 | Give me your sack | 3.0 | Two burglars rob each other. "Give me your sack!" "No, give me YOUR sack!" |
| S03 | Pleasure | 2.9 | They have swapped sacks. They are both delighted. "Pleasure." "Likewise." |
| S04 | The law was gone | 4.0 | The menu board outside the oyster bar. SPAGHETTI. $4, crossed out. $40, crossed out. $400, crossed out. $4,000 A NOODLE. "The law was gone. So was the spaghetti." |
| S05 | Per noodle | 2.2 | He reads it twice. "That's per noodle." |
| S06 | Psst | 4.1 | A man in a doorway. "Psst." He opens his coat. It is lined with spaghetti, one noodle at a time, with price tags. "Spaghetti?" |
| S07 | How much | 4.3 | "How much?" "How much have you got?" |
| S08 | The button | 3.4 | His pocket: lint, a button. "I'll take the button." |
| S09 | One night | 3.5 | The chief, on his feet. "One night! You were gone ONE NIGHT!" |
| S10 | This is crime | 4.4 | He has made a chart. Crime: flat all year, then straight up. The price of spaghetti: the same. A blue line where they both go up: SHRIMP LEAVES. "This is crime. This is when you left." |
| S11 | Coincidence | 2.6 | He studies it for a while. "Could be a coincidence." |
| S12 | They did it | 5.0 | "We checked everybody you ever shot. They did it. All of them." |
| S13 | The mime | 1.4 | "The mime?" |
| S14 | Arson | 1.2 | "Arson." |
| S15 | The librarian | 1.6 | "The librarian?" |
| S16 | Guns | 1.2 | "Guns." |
| S17 | The bread | 1.9 | "The man with the bread?" |
| S18 | Just bread | 3.5 | A long look. "No. That was just bread." |
| S19 | Fed the city | 3.2 | "And the spaghetti fed the whole city." |
| S20 | You ate them | 1.8 | He thinks about where the spaghetti came from. "You ATE them?" |
| S21 | We do not talk about it | 2.4 | The chief looks at the wall. "We don't talk about it." |
| S22 | How many bullets | 4.4 | "How many bullets have you got?" "One." The chief looks at the chart. He looks at Shrimp. He sits down. |
| S23 | Still going | 2.6 | The noisy man. He has not stopped. He has not even slowed down. "WOOOOO! LOUDER!" |
| S24 | Stay back | 3.1 | The two cops, back to back, surrounded. They still have the noodle. "Stay back! I've got a noodle!" |
| S25 | Did you get the bullets | 2.9 | "Shrimp Detective! Did you get the bullets?" |
| S26 | One | 1.7 | "One." |
| S27 | Who won | 2.7 | "One?" "WHO WON?" |
| S28 | And him | 4.9 | One detective, one bullet, a street full of crime, and a wall of loudspeakers. "One bullet. Four hundred crimes. And him." |
| S29 | It was loud | 4.0 | He looks at the gun. He looks at the microphone. "Then I had an idea. It was loud." |
| S30 | Is it the noise | 3.3 | He walks up on the stage. The noisy man stops. For the first time tonight it is quiet. "Oh, hi. Is it the noise?" |
| S31 | How loud does it go | 2.5 | "How loud does it go?" |
| S32 | Nobody ever asked | 3.9 | His lip trembles. "Nobody's ever... asked me that." |
| S33 | Please do not | 3.0 | A big black knob. QUIET? OK. LOUD. LOUDER. He turns it past all of them, to the place in red: PLEASE DON'T. |
| S34 | There has been a complaint | 4.2 | He puts the gun up to the microphone. "There's been... a noise complaint." |
| S35 | Bang | 1.5 | BANG. Into the microphone. With everything turned up to PLEASE DON'T. |
| S36 | The loudest bang there is | 2.6 | The bang comes out of every loudspeaker at once. It goes down the street like weather. Every burglar it meets is spaghetti. |
| S37 | Everywhere | 1.9 | Two men robbing each other. Then two plates of spaghetti robbing each other. |
| S38 | The whole city | 4.6 | From the hill. The bang rolls out over the whole city. The fires go out, one after another, like candles. Then it starts to rain. It is not rain. |
| S39 | It rained | 4.2 | Silence. Spaghetti comes down softly on the street, on the police car, on a man with no eyebrows left to raise. |
| S40 | Beautiful | 3.4 | A noodle lands on his shoulder. He whispers. "That was... beautiful." |
| S41 | Shhh | 2.4 | "Shhh." It says so on the shirt. |
| S42 | Free | 5.0 | Morning. Spaghetti lies knee-deep on the pavement. The menu board: $4,000, crossed out. FREE. PLEASE TAKE SOME. "By morning, spaghetti was free. And crime was down to nobody." |
| S43 | What | 3.7 | The noodle has done its duty. He eats it. "What?" |
| S44 | Some noise complaints | 3.4 | The chief's desk. A tower of paper, taller than the chief. "There have been some noise complaints." |
| S45 | From who | 1.7 | "From who?" |
| S46 | Everyone | 2.6 | "Everyone." |
| S47 | The end card | 5.0 | The title, written in spaghetti on a checked tablecloth. |
