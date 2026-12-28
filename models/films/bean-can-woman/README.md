# Bean Can Woman

There are no beans in this bathroom.

Episode 6 in the [wiki](../../../wiki/README.md): [6. Bathroom beans](https://www.youtube.com/watch?v=iWJZdtLuZqk&list=PLNmQumVO6xuE). Length 1:05.

## Set it up

```
python models/tools/setup_avatar_film.py bean-can-woman
```

The tool prints the commands for one test picture. How these films work is in the [avatar film guide](../../AVATAR-FILMS.md).

- Code: [`film/`](film/). The shots are the functions at the end of [`film.py`](film/film.py)
- Storyboard, from the finished film: [storyboard.jpg](storyboard.jpg)
- Voices ([Kokoro](../../VOICES.md#voices-made-with-kokoro)): The woman `af_heart`, her husband `am_puck`, the news anchor `bm_george`
- Voice recordings: [`vo/`](vo/), one file per line, with words and lengths in [`lines.json`](vo/lines.json)
- Look tests and reference pictures: [`stills/`](stills/)

The whole film, from `workspace/bean-can-woman`:

```
bash render_all.sh
v/bin/python audio3.py
```

The script that joined the pictures was not kept. They are named by shot (`fr/b01_0000.jpg`), in the order b01 to b18, and the sound is `mix.wav`.

## Script

*A sunny bathroom. A WOMAN in a robe and yellow shower cap hops in. From the waist down she is a can of beans. Every hop spills some. She reaches for the shower curtain.*

**HUSBAND (off screen):** Honey? Are there beans out here?

**WOMAN:** No.

*Behind her, a trail of beans crosses the whole floor. She drags a rug over it.*

**WOMAN:** There are no beans.

*One bean is left. She puts the hair clippers on it. They buzz themselves off it. She moves the family DOG onto the next pile. The dog licks its lips.*

**HUSBAND (off screen):** I'm stepping on something.

**WOMAN:** That's the dog.

*She pushes in a full news desk, CHANNEL 8 NEWS: LIVE FROM WHEREVER THIS IS, with a NEWS ANCHOR sitting at it, and parks it over the rest.*

**ANCHOR:** Good evening. There are no beans in this bathroom.

*At last, the shower. Water runs over her cap. She closes her eyes.*

**WOMAN:** Finally.

*The can overflows. Beans pour out from under the curtain and bury the floor.*

**ANCHOR:** This just in.

*The beans reach his desk.*

**ANCHOR:** Beans.

**HUSBAND (off screen):** Honey?

*She peers around the curtain at the flood.*

**WOMAN:** Don't come in.
