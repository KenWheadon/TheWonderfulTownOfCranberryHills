# Wanted

Mr. Finley's family keeps putting up wanted posters to get him home. He thinks the law wants him, so he burns every one.

Not on the playlist yet. Length 2:00, end card included.

## Set it up

```
python models/tools/setup_avatar_film.py wanted
```

The tool prints the commands for one test picture. How these films work is in the [avatar film guide](../../AVATAR-FILMS.md).

The whole film, from `workspace/wanted`:

```
bash b.sh               # 2,797 pictures, about 3 hours on 4 cores. Run again if it stopped
v/bin/python fxall.py         # fire, smoke and colour
v/bin/python audio.py         # voices, music and effects, -14 LUFS
bash edit.sh            # adds the end card and writes film.mp4
```

`b.sh` starts four renderers. Lower that if memory is short.

## What is here

| Path | What it is |
|---|---|
| [`film/wanted.py`](film/wanted.py) | The shots, cameras and lengths. `SHOTS` is at the end |
| [`film/posters.py`](film/posters.py) | The posters and their small print, paper that burns from the middle, the notice board, the staple gun, the milk carton |
| [`film/fam.py`](film/fam.py) | Mr. Finley's family, the same as in [eel-cave](../eel-cave/), with mouths that open wide enough to read on a phone |
| [`film/human.py`](film/human.py), [`film/street.py`](film/street.py), [`film/fx.py`](film/fx.py) | Changed copies: the mother's shoulders, a street without drains, brighter flames on paper |
| [`film/tts/`](film/tts/) | The finished voice lines. `voices.py` records only a missing one |
| [`film/tex/dad.png`](film/tex/dad.png) | Mr. Finley's portrait on the posters |
| [`art/`](art/) | The posters and the milk carton, to look at. `posters.py` draws them |
| [storyboard.jpg](storyboard.jpg) | One picture per shot, from the finished film |

The other modules come from [eel-cave](../eel-cave/film/) and [gummy-money](../gummy-money/film/); `layout-avatar.json` lists them.

Voices ([Kokoro](../../VOICES.md#voices-made-with-kokoro)): Mr. Finley `am_onyx`, their mother `af_heart`, the children `af_nova` and `af_bella`.

## Script

*The mother staples a poster to the town notice board. WANTED. REWARD $40.*

**MOTHER:** There. Now he'll know he's wanted.

**FIRST CHILD:** What about the small print?

*The camera goes in close: "Dad. You are not in trouble. We just want you home. Dinner is at six. Please bring milk."*

**MOTHER:** Everybody reads the small print.

*They come back. The poster is burnt. Only the edges and the last lines are left.*

**SECOND CHILD:** Somebody burnt Dad.

**MOTHER:** Put up another one.

*Posters go up on a tree, a parked car, a shop door and a giant billboard. Every one has a reward and small print about milk. Every one is found burnt.*

**FIRST CHILD:** Who would do this?

**MOTHER:** A monster.

*Mr. Finley walks up to the notice board.*

**FINLEY:** Wanted.

**FINLEY:** By the law.

**FINLEY:** This is about the go-kart.

*He burns it.*

**FINLEY:** Never happened.

*The next poster.*

**FINLEY:** Dinner is at six.

**FINLEY:** That's when, they raid the house.

*A child's drawing: WANTED, MY DAD. He burns that too.*

**FINLEY:** Their sketch artist is terrible.

*The mother walks up to him holding a fresh poster.*

**MOTHER:** Excuse me, sir. Have you seen this man?

**FINLEY:** Oh.

*The poster burns open in her hands. He looks at her through the hole.*

**FINLEY:** Never seen him in my life.

*He leaves.*

**SECOND CHILD:** He looked like Dad.

**MOTHER:** Your father isn't on fire.

*He reads the last line again: "Please bring milk."*

**FINLEY:** They want milk.

**FINLEY:** So the law can be bought.

*End card: WANTED, starring Mr. Finley.*
