# Arm's Length

Business Meh cries when anything is an arm away, so he bought a grabber. Now he is returning it to Todd at Mega Mart, because you have to hold it. The counter is six feet away.

Not on the playlist yet. This is the draft cut, with stand-in voices. Watch it here: [arms-length.mp4](arms-length.mp4), 1:41, 960x540.

## Set it up

```
python models/tools/setup_film.py arms-length
cd workspace/arms-length/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py)
- Script: [SCRIPT.md](SCRIPT.md)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line. `sobs` is Meh's crying from [Business Meh](../business-meh/), line `m5` there
- Word timings for lip sync: [`words.json`](film/words.json)
- Notes from the build: [`film/README.md`](film/README.md)
- The grabber, its tag, the receipt, the pocket, the scanner, the stamp, the yellow line and a counter that floats: [`reach.py`](film/reach.py)
- Mega Mart, from [Return Window](../return-window/): [`store.py`](film/store.py)
- Motion capture clips (CMU): 07_01, 77_02
- No recorded sound effects: [`mix.py`](film/mix.py) makes every sound and all the music. The strut and the sad violin are the tunes from Business Meh

## Voices

| Character | Lines | Voice |
|---|---|---|
| Business Meh | `m1` to `m10` | Kokoro stand-in, `am_liam` + `bm_fable`. His real voice is ElevenLabs, Patrick, `QfWDA4yqzh5toI9L6KNS` |
| Todd, "Next." | `t1`, `t5`, `t10` | His real voice: ElevenLabs, model `eleven_v3`, `RIxlkEgVTlW2XuYWyYjL`, prompt `Next.` One take, used three times |
| Todd, the other lines | `t2` to `t4`, `t6` to `t9` | Kokoro stand-in, `bm_george`, until they are recorded in his real voice |

The stand-in takes of "Next." and their word timings are kept in [`vo/stand-ins/`](vo/stand-ins/).

To put the real voices in: record the lines under the same names in `vo/`, redo `words.json`, and render again the shots where somebody talks, because the lips follow the words.

## Credits

On the end card:

- Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.
- People: MakeHuman (CC0).

Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

37 shots.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | Next in line | 3.8 | Mega Mart, the returns desk. Past the queue struts Business Meh, a giant hairless cat in a pinstripe suit, dangling a grabber. A WET FLOOR sign stands on a floor that is perfectly dry. |
| S02 | Todd | 1.7 | Todd, the returns clerk. Todd: "Next." |
| S03 | The line | 1.9 | Two bare paws walk up and stop exactly at the yellow line. It says WAIT HERE. |
| S04 | Business | 3.3 | Meh: "Business. I'm returning this." The thing hangs from his paw. |
| S05 | The reacher | 2.1 | It is a grabber, for reaching things that are out of reach. The tag: THE REACHER. NEVER REACH AGAIN. $9.99. |
| S06 | Reason for return | 2.2 | Todd: "Reason for return?" |
| S07 | You have to hold it | 2.2 | Meh is appalled: "You have to HOLD it!" |
| S08 | On the counter | 2.2 | Todd: "On the counter, please." |
| S09 | Six feet | 2.8 | What Meh sees. The counter slides away down a tunnel. A caption measures it: DISTANCE TO COUNTER, 6 FEET. |
| S10 | So far | 4.6 | He lifts his arm. It goes up an inch. It shakes. It gives up. "It's so FAR!" |
| S11 | Company policy | 2.5 | Todd: "I can't come around the counter." |
| S12 | The man with the coffee | 1.9 | Behind Meh, a man who has met him before quietly puts a hand over his coffee. |
| S13 | Here it comes | 2.0 | One enormous eye fills up. The lip goes. |
| S14 | Business is bad | 4.2 | He cries. A very great deal comes out. A bubble the size of a melon goes up and pops. |
| S15 | Wet floor | 2.4 | It crosses the yellow line and runs down the store to the counter. The WET FLOOR sign is now correct. |
| S16 | No whining | 2.3 | The level climbs the front of the counter, up to the words NO WHINING. Todd does not look down. |
| S17 | The counter comes to him | 5.0 | The counter floats. It drifts six feet across the store with Todd behind it, and docks against Meh. Ding. The queue floats out the other way. |
| S18 | Next | 1.8 | Todd and Meh, one foot apart. Todd: "Next." |
| S19 | He puts it down | 2.6 | Meh, at once a professional again: "Business." He lets go of the grabber. It falls onto the counter. |
| S20 | Do you have a receipt | 2.0 | Todd: "Do you have a receipt?" |
| S21 | In my pocket | 2.1 | Meh: "It's in my pocket." |
| S22 | Five inches | 2.3 | His breast pocket. A corner of the receipt. His paw hangs just below. DISTANCE TO POCKET, 5 INCHES. |
| S23 | So far again | 2.4 | Meh's eyes fill: "So... far." |
| S24 | Click click | 2.8 | Todd looks at the level. Todd looks at the grabber. Todd picks it up. Click click. |
| S25 | Steady | 3.2 | The claw crosses the last foot as if the pocket might go off. |
| S26 | Do not breathe | 1.6 | Meh holds his breath. His eyes cross. |
| S27 | Extraction | 2.4 | Out comes the receipt. |
| S28 | It works | 3.0 | Todd reads the receipt. Todd looks at the grabber. Todd: "It works." |
| S29 | Works | 1.5 | Under REASON it says DOES NOT WORK. Todd stamps it: WORKS. |
| S30 | That one | 2.1 | Meh's ears go up. "I want THAT one." |
| S31 | The same one | 1.8 | Todd: "It's the same one." |
| S32 | Comes with a Todd | 2.3 | Meh: "Yours comes with a TODD." |
| S33 | Todd thinks about it | 2.4 | Todd looks at his own name tag. He takes the scanner. Nobody has ever checked. |
| S34 | Floor model | 3.6 | BEEP. Todd: "Floor model. No returns." |
| S35 | Sold | 1.7 | Meh, with deep satisfaction: "Business." |
| S36 | Lunch | 4.0 | His office. A tuna sandwich glides in on the end of a claw. His ears go up. His mouth opens. The sandwich stops. DISTANCE TO FOOD, 1 FOOT. |
| S37 | Delivered | 4.6 | The whole room. A yellow line on the carpet. Six feet away, behind his counter, stands Todd, holding a grabber that holds a grabber that holds a grabber. Todd: "Next." Meh's ears go down. |
