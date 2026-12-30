# Not Beans

The Zebra goes to Mane Street Market for a padlock, because somebody could be in his house. His stripes go across the scanner, and the till says he is beans, 1.99. He isn't paying for himself. At closing time he is on the shelf, in the dark, reduced to forty nine cents, and there is a customer with a horn and a hundred dollars.

Not on the playlist yet. This is the first finished cut. Watch it here: [not-beans.mp4](not-beans.mp4), 2:07, 960x540.

## Set it up

```
python models/tools/setup_film.py not-beans
cd workspace/not-beans/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py)
- Script: [SCRIPT.md](SCRIPT.md)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line
- The supermarket (checkout with a belt and a till, sliding doors, bean aisle by day and at night), the padlock, the can opener, the rug and the paper bag: [`market.py`](film/market.py)
- Barb, the Bean Can Woman and her can: [`cast3.py`](film/cast3.py)
- Every sound and all the music, made in code: [`mix.py`](film/mix.py), with the Zebra's own music in [`strut.py`](film/strut.py)
- Notes from the build: [`film/README.md`](film/README.md)
- The Zebra and his purple house come from [Nobody's in My House](../nobody-in-my-house/), the Unicorn from [Mane Street](../mane-street/)
- Motion capture clips (CMU): 77_02, 91_12

## Voices

All free Kokoro voices, so all 35 lines can be made again at no cost.

| Character | Lines | Voice |
|---|---|---|
| The Zebra | `z*` | Kokoro `bm_lewis`, .83, up 2. A stand-in: in Nobody's in My House he is ElevenLabs, Frankie Slim, `eWmswbut7I70CIuRsFwP` |
| Barb | `b*` | Kokoro `af_sarah`, .86, down 1 |
| Bean Can Woman | `w*` | Kokoro `af_heart` |
| The Unicorn | | None. It pays |
| The Mime | | None. He has nothing to declare |

## Credits

On the end card:

- Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.
- People: MakeHuman (CC0). Animals: maxliebscher, animaJS (MIT). Scenery: Poly Haven (CC0).

Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

41 shots.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | One padlock | 4.0 | Mane Street Market. The Zebra walks up to checkout 1. Behind him the Mime is scanning groceries that nobody can see. |
| S02 | It's for my house | 2.6 | A padlock on the belt, and him above it. "It's for my house." |
| S03 | Six fifty | 2.7 | Barb has worked here a long time. BEEP. "Six fifty." |
| S04 | Somebody could be in my house | 3.4 | He leans in to tell her why. "Somebody could be in my house." His stripes go across the scanner. BEEP. |
| S05 | Beans, one ninety nine | 1.7 | The screen: PADLOCK 6.50. BEANS 1.99. |
| S06 | What beans? | 2.9 | "And the beans." "What beans?" |
| S07 | I'm not beans | 2.5 | He looks at the cans. The cans have his stripes. He is offended. "I'm not beans." |
| S08 | Beans | 2.1 | She checks him with the hand scanner. BEEP. "Beans." |
| S09 | Do I look like beans? | 2.5 | "Do I look like beans?" |
| S10 | She checks | 2.1 | She holds up a can next to his face. She looks from one to the other for some time. |
| S11 | Try my good side | 2.5 | He gives her his profile. "Try my good side." BEEP. |
| S12 | Toilet paper | 1.7 | TOILET PAPER 8.99. "Toilet paper." |
| S13 | The other side | 3.0 | "The other side." BEEP. "Still beans." |
| S14 | I'm not paying for me | 4.0 | "It's one ninety-nine." He has his pride. "I'm not paying for me." |
| S15 | He goes home | 2.6 | He leaves without the padlock. "I'm going to my house." |
| S16 | The doors know | 2.8 | The posts by the door go off. The doors shut on his nose. |
| S17 | Beans, at the door | 2.3 | Barb does not look up. "Beans, at the door." |
| S18 | Aisle 4 | 3.4 | He is on the bean shelf. The label says BEANS 1.99. He stands very straight. Nobody says anything. |
| S19 | This is not my house | 2.8 | "This is not my house." |
| S20 | The Bean Can Woman | 3.6 | The Bean Can Woman slides up. She looks along four metres of beans. "There's no beans here." |
| S21 | Thank you | 1.8 | Somebody sees him. "Thank you!" |
| S22 | No beans | 2.6 | "No beans." She holds a rug up to him. She holds it higher. It goes dark. |
| S23 | Excuse me, ma'am? | 3.2 | The rug, on the shelf. "Excuse me, ma'am?" |
| S24 | Reduced | 2.7 | The rug is pulled away. A price gun goes CLACK. "Reduced." He is .49 now. |
| S25 | Forty-nine cents?! | 2.9 | He bends down to read it. This is worse. "Forty-nine cents?!" |
| S26 | Closing time | 4.2 | Closing time. The Mime goes home with two heavy bags of nothing. The lights go off, one row after another. |
| S27 | Nobody's in my house | 4.2 | Dark. He thinks about home. For once it isn't good news. "Nobody's in my house." |
| S28 | Hoofs | 4.0 | Hoofs in the dark. A horn comes round the end of the shelf, then the Unicorn, with a hundred dollars in its teeth. |
| S29 | It compares | 3.4 | It looks at a can. It looks at him. It takes its time. |
| S30 | I'm beans | 2.9 | He thinks it over. He stands up as straight as a can. "I'm beans." |
| S31 | Forty-nine cents | 3.7 | He rides the belt, standing straight. A can opener rides behind him. BEEP. "Forty-nine cents." |
| S32 | That's a hundred | 2.9 | The Unicorn pushes the hundred across with its nose. "That's a hundred." |
| S33 | For beans! | 3.9 | Nobody has ever paid that much for him. "A hundred." He puts a hand on his heart. "For beans!" |
| S34 | Beans to go | 2.3 | The Unicorn takes its shopping home at a gallop. The shopping has its arms up. |
| S35 | Good beans | 3.4 | "Good beans! These are good beans!" |
| S36 | Come in my house | 6.0 | He always says it. "Nobody comes in my house." The Unicorn paid a hundred. "Come in my house." |
| S37 | Nobody gets in now | 3.3 | The new padlock, on the inside of his front door. CLICK. "Nobody gets in now." |
| S38 | It brought its own | 2.6 | He turns round. The Unicorn is in his front room, with the can opener in its teeth. |
| S39 | I'm not beans | 2.9 | His shades go down. "I'm not beans." The can opener starts. |
| S40 | I'm not beans! I'm not beans! | 4.2 | Outside, the street is quiet. His front door shakes. It is locked very well. "I'm not beans! I'm not beans!" |
| S41 | The end | 4.6 | NOT BEANS, and the credits. |
