# Housewarming

The Fire Chief comes home after thirty years of fires and just wants to sit down, but his living room is empty. He orders furniture, and the delivery man brings exactly what he ordered: a throw pillow, thrown; a nightstand, which is the hot dog vendor ("It's night." "I'm standing."); a love seat, which is Pig Man on his tandem ("I love this seat."). All it needs now is a fireplace.

Not on the playlist yet. A quick preview with sound is here: [housewarming-preview.mp4](housewarming-preview.mp4), 640x360, rendered with few samples to check the motion and the timing. The full draft has not been rendered yet. This is the second version: the first one lacked setup and real jokes, so every order now gets a stated want, a literal answer and a reaction.

## The story

- **Citizen:** the Fire Chief, thirty years' experience. He sets the fires, is shocked by them, and puts them out.
- **Want:** "Tonight, I just want to sit down."
- **Impossible fact:** the furniture shop delivers in seconds, and exactly what the words say.
- **Practical objection:** the Chief objects to each delivery. Each one is correct.
- **Steps:** a throw pillow (thrown in his face), a nightstand (the hot dog vendor: "It's night." "I'm standing."), a love seat (Pig Man: "I love this seat." "Close enough."), and the one he makes himself, a fireplace ("Fire." FWOOSH. "Place.").
- **Turn:** at the door the delivery man asks "Same as last night?", and the Chief says he has never ordered furniture in his life. The two black marks on the floor in the first shot are the couch and the armchair.
- **Last beat:** "Same time tomorrow, Chief?" "I've never ordered furniture in my life."
- **In the background:** the delivery man holds out his clipboard from the pillow to the end, and gets his signature at last.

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
| Fire Chief | `c1` to `c14` (`c5` is said twice) | Fire Chief |
| Delivery man | `d1` to `d5` | Delivery man (new) |
| Hot dog vendor | `v1`, `v2` | Hot dog vendor |
| Pig Man | `g1` | Pig Man |

## Credits

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The end card has this line. Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

22 shots, 78 seconds, 82 with the end card.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | Thirty years | 4.8 | Night. The Fire Chief comes home with both hoses to an empty room: one bare bulb, two black marks the shape of a couch and an armchair. "Thirty years of fires." Title. |
| S02 | Sit down | 4.2 | "Tonight, I just want to sit down." He turns to sit. Nothing. |
| S03 | Nothing | 2.8 | "I need furniture." |
| S04 | Start small | 4.6 | The phone. "Furniture? I need everything. Start small." |
| S05 | Same as last night | 4.0 | The doorbell at once. A delivery man with a clipboard and a pillow. "Evening, Chief. Same as last night?" |
| S06 | Never | 3.0 | "I've never ordered furniture in my life." |
| S07 | One throw pillow | 3.6 | "One throw pillow." He throws it into the Chief's face. |
| S08 | A nightstand | 2.8 | The pillow drops. "A nightstand." |
| S09 | One nightstand | 3.4 | "One nightstand." A cart bell. A hot dog stand rolls up to the door. |
| S10 | Hot dog stand | 3.0 | "That's a hot dog stand." |
| S11 | It's night | 2.8 | The vendor looks at the dark window. "It's night." |
| S12 | I'm standing | 2.6 | A beat. "I'm standing." |
| S13 | A love seat | 2.4 | "A love seat." |
| S14 | One love seat | 4.6 | "One love seat." Ring ring. Pig Man rides his tandem in through the front door and parks in the living room. |
| S15 | I love this seat | 3.8 | "I ordered a love seat." Pig Man looks down at his saddle. "I love this seat." |
| S16 | Close enough | 3.2 | The Chief on the back seat. "Close enough." |
| S17 | All it needs now | 4.2 | He looks round. "All it needs now... is a fireplace." |
| S18 | Fire. Place. | 3.4 | The fire hose at the floor. "Fire." FWOOSH. "Place." |
| S19 | FIRE | 3.6 | The whole room is on fire. "Oh my God... FIRE!" |
| S20 | And who put it out | 3.0 | The other hose, on everything. |
| S21 | Out | 2.8 | Black and smoking. Everyone calm. The old marks are still there. |
| S22 | Same time tomorrow | 5.6 | "Same time tomorrow, Chief?" He signs. "I've never ordered furniture in my life." End card. |
