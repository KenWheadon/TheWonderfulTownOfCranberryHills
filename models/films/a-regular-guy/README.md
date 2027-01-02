# A Regular Guy, a commercial

Thirty-nine seconds with a man who lives in the sewer and will come to your house and eat your pickles. It costs nothing. You do not have to call. He is just a regular guy, though.

The idea and nearly all the words are the Creator's. The staging, the sink and the plug are drafts by Claude. The storyboard was approved on Jan 2, 2027. How to make another: [the commercial guide](../../../COMMERCIAL-GUIDE.md).

Watch it here: [a-regular-guy.mp4](a-regular-guy.mp4), 0:39, 1280x720. It is not published yet.

## Set it up

```
python models/tools/setup_film.py a-regular-guy
cd workspace/a-regular-guy/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py), one function per shot in [`pk_acts.py`](film/pk_acts.py)
- Script: [SCRIPT.md](SCRIPT.md)
- Storyboard: [storyboard.jpg](storyboard.jpg), with the times of the finished film
- Voice recordings: [`vo/`](vo/), one file per line, made by [`vor.py`](film/vor.py)
- Word timings for lip sync: [`words.json`](film/words.json)
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clips (CMU): 17_08 for walking, 77_02 for standing
- No Poly Haven assets: the kitchen, the jar and the pickles are made in code

The mix uses no sound files. The jingle and every sound are made in [`mix.py`](film/mix.py) and [`score.py`](film/score.py). Its levels are checked, and two speech recognisers understand every line in it, also as a phone in a noisy room plays it, but nobody had listened to it when it was put here.

## Lore

- The regular guy is new. He is not Manhole Man, who is very long, lives under another lid and is in the rug trade. This one is of normal length. Nobody knows his name, and he has not been asked.
- He can come out of any drain. He came up through the kitchen sink, and he goes home the same way. When he is gone he puts the plug back in, because he was brought up properly.
- One breath through his nose pulls in the curtains, the lamp, Nelson and the jar.
- Money that is shaken in an empty pickle jar turns into a pickle.
- The customer is Nelson, from [Loose Change](../loose-change/) and [An Arm and a Leg](../an-arm-and-a-leg/). He does not speak in this one. He had one jar, for one sandwich.

**What is different from the other commercials:** it is not for a book. Shrimp Detective does not come in, nobody is shot and there is no book in the last picture. The last line is the joke, so nothing comes after it but the plug.

## Voices

| Line | Words |
|---|---|
| `r1` | I live in the sewer! And I eat pickles! |
| `r2` | I'll come to your house, and I'll eat your pickles. |
| `r3` | It doesn't cost anything! Just leave the door open. |
| `r4` | Or don't! |
| `r5` | You don't have to tell me if you have pickles. |
| `r6` | I'll smell them. |
| `r7` | Pickles are gone. You bought pickles, and they're gone. |
| `r8` | I did it. You're welcome. |
| `r9` | Pay me if you want. Money, or pickles. |
| `ra` | All money will be converted into pickles. |
| `rb` | I'm just a regular guy, though. |

All of them are the regular guy: Kokoro, `am_eric` .6 + `am_echo` .4, with the tune widened (`vor.py`). "Or don't" is said as a cheerful "Or don't!" because a recogniser heard the flat one as "Lord don't".

## Credits

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The last picture has this line. People: MakeHuman (CC0). The words on the picture are set in Luckiest Guy (Apache 2.0, [licence](../../licenses/font-luckiestguy-Apache-2.0.txt)). Everything else is in [CREDITS.md](../../CREDITS.md).
