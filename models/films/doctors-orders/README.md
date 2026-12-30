# Doctor's Orders

Cheeto Clown is at the doctor's. The doctor locks up his Cheetos, and he gets them back when he follows doctor's orders: CUT DOWN, DROP 10 POUNDS, WATCH WHAT YOU EAT and GET IN SHAPE. He follows all four, to the letter. The next patient is a goat in a tie, who eats everything.

**Almost good, needs a bit more polish: see [HANDOFF.md](HANDOFF.md).** Not on the playlist yet. A light preview for review is in the folder: [doctors-orders-preview.mp4](doctors-orders-preview.mp4), 1:26, 640x360. The full render waits for the Creator's yes.

## Set it up

```
python models/tools/setup_film.py doctors-orders
cd workspace/doctors-orders/film
python film.py board --shot S01
```

- Code: [`film/`](film/). The shot list is [`shots.py`](film/shots.py), the room and everything in it [`orders.py`](film/orders.py), the clown after he got in shape [`triangle.py`](film/triangle.py)
- Script: [SCRIPT.md](SCRIPT.md)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line, made by [`voices.py`](film/voices.py)
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clip (CMU): 77_02
- No Poly Haven assets and no recorded sound effects: the set is made in code, and [`mix.py`](film/mix.py) makes every sound and all the music

## Voices

| Character | Lines | Voice |
|---|---|---|
| Cheeto Clown | `c_*` | Kokoro, half `am_adam`, half `am_puck`, lifted, louder when he shouts |
| The doctor | `d_*` | Kokoro `bm_lewis`, slow and flat |
| The goat | | None. He has his mouth full |

## Credits

On the last card:

- Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.
- People: MakeHuman (CC0). Animals: maxliebscher, animaJS (MIT).

Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | How many bags | 3.3 | The doctor's office. Cheeto Clown sits on the table, eating Cheetos. The next patient, a goat in a tie, eats a magazine. On the wall: KNOW YOUR SHAPES, and an empty glass cabinet. "How many bags a day?" |
| S02 | Just one | 1.7 | His mouth is full. "Just one." |
| S03 | At a time | 3.2 | He scratches his wig. Bags come out of the wig, the collar and both sleeves, and they keep coming. "...At a time." |
| S04 | No more of these | 2.4 | The doctor takes the bag out of his hands. "No more of these." |
| S05 | My Cheetos | 1.6 | "My CHEETOS?!" |
| S06 | Under glass | 2.0 | The bag goes into the glass cabinet, where everyone can see it. Click. "You get them back..." |
| S07 | One: cut down | 4.8 | A flip chart: DOCTOR'S ORDERS. "...when you follow doctor's orders." He throws the page over. CUT DOWN. "One. Cut down." |
| S08 | An idea | 2.8 | He looks at his bag. He looks at the palm. "Okay!" He pulls a saw out of his wig. |
| S09 | Cutting down | 1.8 | He saws at the potted palm. The doctor watches. |
| S10 | Timber | 2.4 | "TIMBER!" Down it comes, right past the doctor. He does not move. |
| S11 | I meant the chips | 3.4 | "I meant the chips." He points at the palm. "It's down." The goat has started on it. |
| S12 | Two: drop ten pounds | 3.7 | The doctor looks at the page. It is down. Tick. DROP 10 POUNDS. "Two. Drop ten pounds." |
| S13 | Ten pounds | 1.0 | A dumbbell on the floor: 10 LB. An orange hand takes it. |
| S14 | He drops it | 1.3 | He holds it out over the doctor's shoe, very proud, and lets go. |
| S15 | Clang | 0.9 | CLANG. |
| S16 | Ow | 2.7 | The doctor does not move. Nothing moves, except one eye. "...Ow." Somebody is still chewing. |
| S17 | Three: watch what you eat | 3.8 | A shaky tick, and one very large bandage. WATCH WHAT YOU EAT. "Three. Watch what you eat." |
| S18 | He watches it | 3.4 | He has a carrot. His eyes do not leave it: up, down, and all the way in. CRUNCH. |
| S19 | I saw everything | 2.6 | He leans over to the doctor, like a witness. "I saw everything." |
| S20 | Four: get in shape | 3.4 | Tick. GET IN SHAPE. "Four. Get in shape." |
| S21 | A year | 2.1 | "That one takes a year." He knows his patients. |
| S22 | He looks around | 1.7 | He looks at his bag. He looks at the poster: KNOW YOUR SHAPES. |
| S23 | Know your shapes | 1.0 | TRIANGLE. |
| S24 | One minute | 1.3 | "One minute." |
| S25 | Behind the curtain | 3.4 | He goes behind the curtain. Elbows. Squeaks. Something goes boing. The doctor looks at his watch. |
| S26 | In shape | 2.8 | The curtain opens. He is a triangle. |
| S27 | That's a triangle | 2.4 | The doctor takes his time. "That's a triangle." |
| S28 | That's a shape | 1.6 | "That's a SHAPE!" |
| S29 | He has a point | 1.1 | Tick. |
| S30 | He gets them back | 2.6 | The doctor hands over the bag. "...Doctor's orders." |
| S31 | Hello, beautiful | 2.9 | "Hello, beautiful." The goat, who eats everything, leans in. CRUNCH. |
| S32 | Nobody says anything | 1.9 | The goat chews. The doctor looks. The clown looks up at what is not there. |
| S33 | Out of shape | 2.3 | "You're out of shape." He holds out his hand for the bag. |
| S34 | Trapezoid | 3.0 | He holds on to his bag. He looks at the poster. "TRAPEZOID!" |
| S35 | Doctor's Orders | 3.8 | The title, on the flip chart. |
