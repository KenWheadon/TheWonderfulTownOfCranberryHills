# Sewer Man

A very long man with a sewer grate on his head orders one large pepperoni pizza. The wiki calls him Manhole Man.

Episode 5 in the [wiki](../../../wiki/README.md): [5. Pizza grate](https://www.youtube.com/watch?v=HM_-tUbdUZ4&list=PLNmQumVO6xuE). Length 1:05.

## Set it up

```
python models/tools/setup_avatar_film.py sewer-man
```

The tool prints the commands for one test picture. How these films work is in the [avatar film guide](../../AVATAR-FILMS.md).

- Code: [`film/`](film/). The shots are the functions at the end of [`film.py`](film/film.py)
- Storyboard, from the finished film: [storyboard.jpg](storyboard.jpg)
- Voices ([Kokoro](../../VOICES.md#voices-made-with-kokoro)): Sewer Man `bm_george`, Deb `af_kore`, gnomes `am_puck`, `am_fenrir`, `bm_fable`, `am_echo`, `bm_lewis` (one line each, in `voices_gnomes.py`)
- Voice recordings: [`vo/`](vo/), one file per line, with words and lengths in [`lines.json`](vo/lines.json)
- Look tests and reference pictures: [`stills/`](stills/)

The whole film, from `workspace/sewer-man`:

```
bash run.sh
v/bin/python audio.py
bash edit.sh film.mp4
```

## Script

*A pizza shop. SEWER MAN enters: teal suit, pinstripe moustache, a sewer grate on his head and a very long snake body that keeps on coming through the door. DEB is at the counter.*

**SEWER MAN:** Good afternoon. One large pepperoni pizza, please.

**DEB:** One large pepperoni.

*The box opens. Pineapple.*

**SEWER MAN:** This is pineapple.

**DEB:** Yes.

**SEWER MAN:** I ordered pepperoni.

*The next box opens. A brown leather shoe.*

**SEWER MAN:** This is a shoe.

**DEB:** It's a large.

*The tip of his tail taps. Another box, printed PIZZA: HOT & CORRECT. Inside is a sewer grate.*

**SEWER MAN:** This is a sewer grate.

**DEB:** With pepperoni.

*He rears up to the ceiling, arms wide.*

**SEWER MAN:** That's enough!

*Deb slides over one more box.*

**DEB:** Large pepperoni.

*It is finally right. He hears tiny boots. A crowd of GNOMES runs in, climbs on the counter and eats the whole pizza. Only crumbs are left. One gnome sits on his grate, still chewing.*

**SEWER MAN:** They ate it. They ate all of it.

**SEWER MAN:** I waited forty minutes. I had a coupon!

**DEB:** Do you want to order another one?

*A very long pause.*

**SEWER MAN:** One. Large. Pepperoni.

**DEB:** One large shoe.
