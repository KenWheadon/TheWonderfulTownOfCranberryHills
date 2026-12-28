# Gummy Money

Dry Eye Eel fishes money out of the drains and spends all of it on gummy bears. They are not gummy bears.

Episode 22 in the [wiki](../../../wiki/README.md): [22. Gummy bears on sale](https://www.youtube.com/watch?v=zM70gdecTyM&list=PLNmQumVO6xuE). Length 1:12.

## Set it up

```
python models/tools/setup_avatar_film.py gummy-money
```

The tool prints the commands for one test picture. How these films work is in the [avatar film guide](../../AVATAR-FILMS.md).

- Code: [`film/`](film/). The shots are the functions at the end of [`film.py`](film/film.py)
- Storyboard, from the finished film: [storyboard.jpg](storyboard.jpg)
- Voices ([Kokoro](../../VOICES.md#voices-made-with-kokoro)): Dry Eye Eel and the crab `bm_lewis` at two pitches, the shopkeeper `af_kore`
- Voice recordings: [`vo/`](vo/), one file per line, with words and lengths in [`lines.json`](vo/lines.json)
- Look tests and reference pictures: [`stills/`](stills/)

The whole film, from `workspace/gummy-money`:

```
bash rb.sh 3600         # seconds; repeat until all pictures are there
v/bin/python audio.py
bash edit.sh film.mp4
```

## Script

*DRY EYE EEL walks along the street with a bucket and stops over a sewer grate. Notes and coins lie at the bottom.*

**EEL:** There's money down there.

**EEL:** That's a lot of gummy bears.

*His neck goes down through the bars. He spits wet money into the bucket. He does it at grate after grate.*

**EEL:** Fourteen dollars.

**EEL:** And a tooth.

*SWEET DEALS CANDY. The board reads: Gummy bears, SOLD OUT. Something in a sack, $14. He puts the bucket on the counter.*

**EEL:** All of it. On gummy bears.

**SHOPKEEPER:** All of it?

**EEL:** All of it.

*A huge sack lands on the counter. A SALE! sticker covers half the label.*

**SHOPKEEPER:** No refunds.

*A bench, the sack beside him.*

**EEL:** Finally.

*He chews. He slows down. He pulls a green one out, and it stretches. The sticker drops off the label: GUMMY BOOGERS.*

**EEL:** Ah, dang it.

*A giant CRAB in a blue tracksuit rises behind the bench.*

**CRAB:** Aye, gummies.

*The eel looks up.*

**EEL:** They're boogers.

*The crab grabs him instead and eats him, sneakers last. One shoe is left on the pavement.*

**CRAB:** Bit dry.

*He helps himself to the sack. Title: GUMMY MONEY, starring Dry Eye Eel*
