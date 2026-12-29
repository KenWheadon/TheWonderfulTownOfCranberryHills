# Housewarming

The Fire Chief comes home after a long shift to a living room with nothing in it. He orders furniture, and everything he orders arrives at once, exactly as he said it: a throw pillow, thrown; a nightstand, which is a hot dog stand at night; a two-seater, which is Pig Man on his tandem. At last he has somewhere to sit. Then the vendor needs a light.

Not on the playlist yet. A quick preview with sound is here: [housewarming-preview.mp4](housewarming-preview.mp4), 640x360, rendered with few samples to check the motion and the timing. The full draft has not been rendered yet.

## The story

- **Citizen:** the Fire Chief, thirty years' experience. He sets the fires, is shocked by them, and puts them out.
- **Want:** somewhere to sit down after work.
- **Impossible fact:** whatever he orders arrives in seconds, exactly as worded.
- **Practical objection:** the delivery man needs a signature. The vendor points out that it is night.
- **Steps:** a throw pillow (thrown in his face), a nightstand (a hot dog stand, it's night), a two-seater (Pig Man and his tandem: "Two seats... One me." "One me." "Perfect.").
- **Turn:** the vendor's lighter will not light. The Chief is happy to help, with the fire hose, then with the water hose.
- **Last beat:** "Same time tomorrow?" "Same time tomorrow." The two black marks on the floor in the first shot, the shape of a couch and an armchair, were the last two times.
- **In the background:** the delivery man holds out his clipboard from his first shot to the last, and gets his signature at the very end. The vendor tries to light his grill.

## Set it up

```
python models/tools/setup_film.py housewarming
cd workspace/housewarming/film
python film.py board --shot S01
```

- `./board.sh S01 S02 ...` makes the storyboard stills, `python story.py ../storyboard.jpg` the sheet.
- `./preview.sh` then `./join.sh test` makes the quick preview (about half an hour on four cores).
- `./chunk.sh` then `./join.sh` makes the draft at 960x540 and the 1080p film with a phone copy (about an hour of pictures on four cores at 2 seconds each).
- Code: [`film/`](film/), shots in [`shots.py`](film/shots.py), the room, the delivery man, the stand without its umbrella, the pillow and the clipboard in [`house.py`](film/house.py)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line, word timings in [`words.json`](film/words.json)
- Motion capture clips (CMU): 07_01, 77_02, 88_06, 104_56
- No recorded sound effects: [`mix.py`](film/mix.py) makes every sound and all the music, and masters to -14 LUFS
- Built from Mood Lighting (the Fire Chief, his hoses, the fire), with the tandem and the pig's legs from Lunch Ends at Two and the hot dog vendor and his stand from Second Opinion. No Poly Haven downloads are needed.

## Voices

All recorded [with Kokoro](../../VOICES.md#record-a-new-line) by [`record.py`](film/record.py). ElevenLabs was not connected when the film was made, so the Fire Chief, Pig Man and the hot dog vendor use their Kokoro voices from `voices-kokoro.json`. Nobody has listened to the lines yet.

| Character | Lines | Name in `voices-kokoro.json` |
|---|---|---|
| Fire Chief | `c1` to `c11` | Fire Chief |
| Delivery man | `d1` to `d3` | Delivery man (new) |
| Hot dog vendor | `v1`, `v2` | Hot dog vendor |
| Pig Man | `g1`, `g2` | Pig Man |

## Credits

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The end card has this line. Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

20 shots, 72 seconds, 76 with the end card.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | Long shift | 5.0 | Night. The Fire Chief walks into an empty room: bare boards, one bare bulb, two black marks on the floor the shape of a couch and an armchair. "Long shift." Title. |
| S02 | Nothing to sit on | 3.6 | He turns to sit down. Nothing. "I need furniture." |
| S03 | Start small | 4.0 | The phone. "Start small. One throw pillow." |
| S04 | Ding-dong | 2.6 | Before he has hung up, the doorbell. A delivery man with a throw pillow. |
| S05 | Throw pillow | 3.6 | He throws it into the Chief's face. "Throw pillow." |
| S06 | Sign here | 2.8 | A clipboard. "Sign here." The Chief is already dialing. |
| S07 | A nightstand | 2.6 | "A nightstand." |
| S08 | Ding | 3.0 | A cart bell. A hot dog stand rolls up to the front door. |
| S09 | It's night | 4.6 | The stand is in the living room. "I said a NIGHT stand." The vendor looks at the dark window. "It's night." |
| S10 | Go big | 3.0 | "Go big. A two-seater." |
| S11 | Ring ring | 4.4 | A bicycle bell. Pig Man rides his tandem in through the front door, four legs pedaling, and parks in the living room. |
| S12 | Two seats | 3.6 | He looks at the empty back seat. "Two seats... One me." |
| S13 | One me | 3.8 | The Chief, hand on his chest: "One me." Pig Man: "Perfect." |
| S14 | Home | 4.2 | On the back seat. "Ahhh. Home." The vendor's lighter will not light. The clipboard is still out. |
| S15 | Got a light? | 2.6 | Click. Click. "Got a light?" |
| S16 | Allow me | 2.8 | The Chief raises the fire hose. "Allow me." FWOOSH. |
| S17 | FIRE | 3.6 | The living room is on fire. "Oh my God... FIRE!" Pig Man does not move. |
| S18 | And who put it out | 3.0 | The other hose, on everything. |
| S19 | Out | 4.0 | Black and smoking. Everyone calm. The old marks are still there. |
| S20 | Same time tomorrow | 5.4 | "Same time tomorrow?" He signs. "Same time tomorrow." End card. |
