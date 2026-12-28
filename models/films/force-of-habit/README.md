# Force of Habit

A jester who is cured. He only juggles his own three balls. And a pie, a hat, a chicken, a baby and the king.

Episode 32 in the [wiki](../../../wiki/README.md): [32. Force of habbit](https://www.youtube.com/watch?v=cinZWl7DcWU&list=PLNmQumVO6xuE). Length 1:20.

## Set it up

```
python models/tools/setup_avatar_film.py force-of-habit
```

The tool prints the commands for one test picture. How these films work is in the [avatar film guide](../../AVATAR-FILMS.md).

- Code: [`film/`](film/). The shots are the functions at the end of [`film.py`](film/film.py)
- Storyboard, from the finished film: [storyboard.jpg](storyboard.jpg)
- Voices ([Kokoro](../../VOICES.md#voices-made-with-kokoro)): The jester `bm_fable`, the baker `bf_isabella`, the guard `am_michael`, the man with the chicken `bm_daniel`, the mother `bf_emma`, the baby `af_bella`, the king `bm_george`
- Voice recordings: [`vo/`](vo/), one file per line, with words and lengths in [`lines.json`](vo/lines.json)
- Look tests and reference pictures: [`stills/`](stills/)

The whole film, from `workspace/force-of-habit/s`:

```
bash go.sh              # in the background; repeat until all pictures are there
../v/bin/python audio.py
mkdir -p ../out; bash edit.sh   # writes ../out/force-of-habit.mp4
```

`audio.py` in this film is the best one to copy for sound that is clear on a phone.

## Script

*A medieval street. An ANTEATER dressed as a court JESTER walks along juggling three red and white balls.*

**JESTER:** Only my own three balls today. Nobody else's things. I am cured.

*He passes a window marked PIES. A pie joins the balls.*

**BAKER:** Excuse me. Is that my pie?

**JESTER:** No, no. These are my juggling balls. Ball. Ball.

**JESTER:** Pie.

*He sees it.*

**JESTER:** That's not a ball!

**JESTER:** Aaaaaah!

*Everything drops and explodes into whipped cream and fish. The baker has a fish on her hat.*

**BAKER:** That was apple.

**JESTER:** Right. New street. New me.

*He passes a seated GUARD in a green hat. The hat joins in. The guard is bald.*

**GUARD:** Is that my hat?

*Boom. Cream and fish. Next, he is juggling a chicken.*

**MAN:** Is that my chicken?

*Boom. He passes a MOTHER and an empty cradle.*

**MOTHER:** Excuse me. Have you seen my baby?

**JESTER:** Sorry, madam. I've got my hands full.

*He comes nose to nose with what he is juggling.*

**JESTER:** That's a baby.

**JESTER:** That's a baby!

**JESTER:** Waaaaaaah!

**MOTHER:** Aaaaaah!

*The baby sails up against the blue sky. Boom. It lands, delighted, on a hill of whipped cream.*

**BABY:** Again.

*The throne room.*

**JESTER:** Your Majesty, I am cured. I only juggle what's mine.

*The KING is in mid-air.*

**KING:** Then put me down.

**JESTER:** Oh, no.

*Boom. The king stands in cream with a fish on his head. The jester is juggling fish.*

**JESTER:** These aren't mine either.

*Title: Force of Habit*
