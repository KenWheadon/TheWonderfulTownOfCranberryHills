# Lunch Ends at Two

Mr. Noon, a gunslinger with a clock for a head, wants a bowl of soup. Soup is ready at 2:00, lunch ends at 2:00, and he winds time back until he fits in between.

Not on the playlist yet. Watch it here: [lunch-ends-at-two.mp4](lunch-ends-at-two.mp4), 1:57, 768x432. It is the first film made from [the story guide](../../../STORY-GUIDE.md).

## Set it up

```
python models/tools/setup_film.py lunch-ends-at-two
cd workspace/lunch-ends-at-two/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line. `c1` to `c3` are the cuckoo, a whistle with no voice
- Word timings for lip sync: [`words.json`](film/words.json)
- Notes from the build: [`film/README.md`](film/README.md)
- Mr. Noon, Doreen, the bees, the flip clock, the signs and the soup: [`noon.py`](film/noon.py). The diner seen from both sides, with a street outside: [`room.py`](film/room.py)
- Motion capture clips (CMU): 07_01, 09_01, 17_08, 77_02, 88_06, 104_53
- No Poly Haven downloads, and no recorded sound effects: [`mix.py`](film/mix.py) makes every sound and all the music

## Voices

All recorded [with Kokoro](../../VOICES.md#record-a-new-line).

| Character | Lines | Kokoro voice | Pitch |
|---|---|---|---|
| Mr. Noon | `n1` to `n6` | `am_fenrir+am_onyx` | -1 |
| Doreen | `d1` to `d9` | `af_sarah+af_kore` | -1 |
| Man with the pie | `p1` | the Trucker's, `am_liam+am_santa` | +1 |

## Credits

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The end card has this line. Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

41 shots, in the order of the film. The numbers in `shots.py` jump, because some shots were added late.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | One minute past | 3.5 | The wall of a diner. Two signs: LUNCH ENDS AT 2:00. SOUP READY AT 2:00. Between them a flip clock. It says 2:00. Clack. 2:01. |
| S02 | A stranger | 3.2 | The door swings open on a white hot street. Boots. A gun belt. We do not see his face. |
| S03 | Mr. Noon | 3.4 | The hat comes up. Under it is a clock. 2:01. Title. |
| S04 | Soup | 3.5 | At the counter he draws a soup spoon from the holster, spins it, and lays it down. "Soup. Please." Outside, Pig Man goes by on his tandem. |
| S05 | Lunch ends at two | 2.7 | Doreen has worked here a long time. Her hair is a beehive. "Lunch ends at two." The clock behind her says 2:01. |
| S06 | Never late | 2.9 | "I'm never late." His hand comes up to his own minute hand. |
| S07 | He winds it back | 2.0 | The fist closes. Rust. He drags the minute hand back from 2:01 to 1:59. |
| S08 | The pie comes back | 1.7 | The man next door un-eats his pie, forkful by forkful. |
| S09 | Everything comes back | 1.5 | The fan, the ketchup and Pig Man all go backwards. |
| S10 | One fifty-nine | 1.3 | The wall clock follows him down to 1:59. |
| S11 | It's one fifty-nine | 2.7 | "It's one fifty-nine." And on his face it is. |
| S12 | So it is | 3.4 | Doreen turns, looks at the wall, turns back. "So it is." |
| S13 | Then I'll have the soup | 2.3 | "Then I'll have the soup." |
| S14 | Soup's ready at two | 2.3 | "Soup's ready at two." So says the wall. |
| S15 | The wait | 2.9 | They look at each other. The fan turns. Down the counter the Moray Eel hits a ketchup bottle. Nothing comes out. |
| S40 | Cuckoo | 2.5 | It is two o'clock. A little door opens in the hat. The cuckoo whistles twice. His eyes go up to look. |
| S16 | Order up | 2.3 | The hatch. A bowl of soup slides in under the lamps. Ding. |
| S17 | She does not hurry | 4.0 | Doreen carries the bowl the whole length of the counter. She has never hurried in her life. |
| S18 | Clack | 1.0 | 2:01. |
| S19 | Lunch is over | 4.6 | One foot from the counter, she stops. "Lunch ends at two." The soup goes back. |
| S20 | His eyes | 1.4 | His eyes. |
| S21 | Her eyes | 1.4 | Her eyes. A bee. |
| S22 | The draw | 1.7 | His fingers twitch beside his face. He draws. |
| S23 | She goes back | 1.7 | Doreen walks backwards, with the soup, exactly as slowly. |
| S24 | One stool closer | 5.0 | He has moved one stool closer. The cuckoo whistles, tired. She stops to fill the pie man's coffee. Clack. She looks at the soup. She takes it away. |
| S25 | Again | 1.5 | Back it all goes. The pie man has begun to notice. |
| S26 | One inch | 4.4 | Now he sits right opposite the hatch, spoon out. The little door opens. One whistle. The bowl comes down. It is one inch from the counter. Clack. It goes back up. The spoon hits the counter. |
| S27 | Four times | 3.6 | The man puts down his fork. "I have eaten this pie four times." |
| S28 | Four pies | 2.9 | Doreen writes it down. "That's four pies." |
| S29 | Nobody move | 3.4 | A spring has come out of his head. His hat is on crooked. He takes hold of himself with both hands. "Nobody move." |
| S30 | Two o'clock exactly | 2.6 | 2:01. 2:00 and a bit. 2:00 exactly. He holds it there. The ticking stops. |
| S31 | Nobody moves | 3.2 | Everything stops. The fan. The fork. Pig Man, outside, halfway through falling off. The ketchup has finally left the bottle and hangs in the air. Then, footsteps. |
| S38 | The ketchup | 2.7 | The Moray Eel has waited all film for this ketchup. It hangs in the air. Doreen slides his plate under it on her way past. |
| S39 | Except one | 2.6 | She walks on, in no hurry, and stops in front of Mr. Noon. |
| S32 | I said | 3.0 | He can only move his eyes. "I said... nobody move." |
| S33 | Till six | 2.5 | "I'm on till six." The bees are on till six too. |
| S34 | Soup | 2.6 | Doreen puts the bowl down. It touches the counter. Next to it lies the spoon. |
| S35 | A bowl of soup | 1.5 | Soup, at last. He looks at it. He looks at the spoon. |
| S41 | No hands | 3.3 | He looks at the spoon. He looks at his left hand. He looks at his right hand. He leans in and puts his lips out. |
| S36 | Give it a minute | 5.6 | "Careful. It's hot." She thinks about it. "Give it a minute." |
| S37 | Two o'clock | 2.7 | He looks at the soup. He looks at her. Both hands stay where they are. It is two o'clock. It is going to be two o'clock for some time. |
