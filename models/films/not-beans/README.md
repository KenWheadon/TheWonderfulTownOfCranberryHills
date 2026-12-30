# Not Beans

The Zebra goes to Mane Street Market for a padlock, because somebody could be in his home. The scanner reads the stripes on his neck and says he is beans, and the scanner is always right. He goes on the shelf. Everybody buys beans except him, until there is a customer with a horn.

Ken approved this cut on Dec 30, 2026. Not on the playlist yet. It is the second cut, made from his notes on the first. Watch it here: [not-beans.mp4](not-beans.mp4), 1:19, 960x540. The first cut (2:07, 41 shots, with the night, the hundred dollars and the can opener) is in commit `0a78f48`.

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
- The supermarket (checkout with a belt and a till, sliding doors, the wall of padlocks, the bean aisle), the padlock, the can opener, the rug and the paper bag: [`market.py`](film/market.py)
- Barb, the Bean Can Woman and her can: [`cast3.py`](film/cast3.py)
- Every sound and all the music, made in code: [`mix.py`](film/mix.py), with the Zebra's own music in [`strut.py`](film/strut.py)
- Notes from the build: [`film/README.md`](film/README.md)
- The Zebra comes from [Nobody's in My House](../nobody-in-my-house/), the Unicorn from [Mane Street](../mane-street/)
- Motion capture clips (CMU): 77_02, 91_12

## Voices

All free Kokoro voices, so all 19 lines can be made again at no cost.

| Character | Lines | Voice |
|---|---|---|
| The Zebra | `z*` | Kokoro `bm_lewis`, .83, up 2. A stand-in: in Nobody's in My House he is ElevenLabs, Frankie Slim, `eWmswbut7I70CIuRsFwP` |
| Barb | `b*` | Kokoro `af_sarah`, .86, down 1 |
| Bean Can Woman | `w*` | Kokoro `af_heart` |
| The Unicorn | | None. It pays |

## Credits

On the end card:

- Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.
- People: MakeHuman (CC0). Animals: maxliebscher, animaJS (MIT). Scenery: Poly Haven (CC0).

Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

27 shots.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | In he comes | 2.6 | The doors of Mane Street Market slide open and the Zebra walks in, with his own music. |
| S02 | Padlocks | 2.6 | He knows what he wants. The wall says PADLOCKS and it is all padlocks. |
| S03 | Nobody gets in my home | 3.0 | He picks the biggest padlock and holds it up. "Nobody gets in my home." CLICK. |
| S04 | Padlock | 2.4 | The padlock on the counter. Barb points the scanner at it. BEEP. "Padlock." |
| S05 | Beans | 2.5 | Then she points it at him. The red line goes up his stripes. BEEP. "Beans." |
| S06 | Beans, one ninety nine | 1.5 | The screen: PADLOCK 6.50. BEANS 1.99. |
| S07 | I'm not beans | 2.9 | He looks at the cans of beans. They have his stripes. "What? I'm not beans." |
| S08 | The scanner is always right | 3.6 | "That's not what the scanner says." Barb points at the sign above her. THE SCANNER IS ALWAYS RIGHT. |
| S09 | The other side | 3.9 | "Try the other side." He gives her the other side. She takes her time. BEEP. "Still beans." |
| S10 | This is ridiculous | 2.3 | "This is ridiculous." |
| S11 | I'm going home | 4.2 | "I'm going home. Somebody could be in my home." |
| S12 | The doors shut | 2.6 | The posts by the door go off. The doors shut on his nose. |
| S13 | Unpaid for beans | 3.0 | "Security. Unpaid for beans." |
| S14 | The bean aisle | 2.6 | He is on the bean shelf. The label says BEANS 1.99. He stands very straight. Nobody says anything. |
| S15 | This is not my home | 2.6 | "This is not my home." |
| S16 | The Bean Can Woman | 3.6 | The Bean Can Woman slides up. She looks along four metres of beans. "There's no beans here." |
| S17 | Thank you | 1.8 | Somebody sees him. "Thank you!" |
| S18 | No beans | 2.6 | "No beans." She holds a rug up to him. She holds it higher. It goes dark. |
| S19 | Excuse me, ma'am? | 3.2 | The rug, on the shelf. "Excuse me, ma'am?" |
| S20 | Reduced | 2.7 | The rug is pulled away. A price gun goes CLACK. "Reduced." He is .49 now. |
| S21 | Forty-nine cents?! | 2.7 | He bends down to read it. This is worse. "Forty-nine cents?!" |
| S22 | The last beans | 4.0 | BEEP. BEEP. BEEP. All the other beans get bought. Nobody wants him. |
| S23 | A customer | 3.2 | The Unicorn is out shopping. It looks at him. He stands up very straight. |
| S24 | On the belt | 3.0 | He rides the belt to the till, standing as straight as a can. The Unicorn is next in line, with a can opener. |
| S25 | Beans, again | 2.3 | Barb points the scanner up at him. BEEP. "Beans." |
| S26 | I'm beans | 4.6 | He is on the belt, at the till, and somebody is buying him. It goes to his heart. He tells the Unicorn. "I'm beans!" |
| S27 | The end | 3.4 | NOT BEANS, and the credits. |
