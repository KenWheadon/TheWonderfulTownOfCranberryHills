# Gummy Bear Emporium, a commercial

Twenty-three seconds with a guy who sells gummy bears. The shop is next door to Tracksuit Suits, and it is robbed through the wall the whole time. He has noticed that he is robbed. He has not noticed the hole.

For Shrimp Detective Volume 3. The shop and most of the words are Ken's idea. **Volume 3 has no cover yet**, so the book in the last picture wears the draft title page of the [rough book](../../manga/VOLUME-3.md). The storyboard and the finished film were approved on Jan 1, 2027. How to make another: [the commercial guide](../../../COMMERCIAL-GUIDE.md).

Watch it here: [gummy-bear-emporium.mp4](gummy-bear-emporium.mp4), 0:23, 1280x720. It is not published yet.

## Set it up

```
python models/tools/setup_film.py gummy-bear-emporium
cd workspace/gummy-bear-emporium/film
python film.py board --shot S01
```

Shot S08 has Dry Eye Eel in it, who comes from the [avatar films](../../AVATAR-FILMS.md). It also needs `setup_avatar_film.py blind-spot` in the same `workspace/` folder, or `AVATAR_WS` set to where that is. The other eight shots do not.

- Code: [`film/`](film/), shot list in [`shots_gum.py`](film/shots_gum.py)
- Storyboard: [storyboard.jpg](storyboard.jpg), with the times of the finished film
- Voice recordings: [`vo/`](vo/), one file per line, and [`src/`](src/), the ElevenLabs recording that Shrimp Detective's lines were cut from
- Word timings: [`words.json`](film/words.json)
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clip (CMU): 77_02 for standing

The mix uses no sound files. The toy box jingle, the jars, the paper flap, the shot and the chewing are made in [`mix3.py`](film/mix3.py) and [`score_gum.py`](film/score_gum.py). Its levels are checked, and two speech recognisers understand every line in it, but nobody had listened to it when it was put here.

## Lore

- The seller is the man in the loud shirt from [Noise Complaint](../noise-complaint/). He had no name and no job. His name tag says HELLO I AM A GUY, so he still has no name.
- The hole is behind a poster for TRACKSUIT SUITS, NEXT DOOR. The small print says WE HEARD NOTHING.
- The claw in the blue sleeve is the Tracksuit Crab. The hand in the red sleeve is Dry Eye Eel. They also take Granny's dollar, his last bear, and the book.
- Shrimp Detective's entrance: he is the next customer in line, with a dollar. He only wants one gummy bear.
- What is different about this ending: he shoots the victim. The real thieves look out of the hole behind him, chewing, and he does not turn round.
- What lands on the spaghetti: the name tag.

The words are drafts by Claude from Ken's own, for Ken to change.

## Voices

| Line | Who | Words | Voice |
|---|---|---|---|
| `y1` | The guy | Gummy Bear Emporium! | Kokoro |
| `y2` | The guy | We're here until we're not! | Kokoro |
| `y3` | The guy | Buy them before they're stolen! I'm not kidding! | Kokoro |
| `y4` | The guy | Nobody pays us! Please! Pay us! | Kokoro |
| `y5` | The guy | It's me! Just a guy with some gummy bears! | Kokoro |
| `s1` | Shrimp Detective | One gummy bear, please. | ElevenLabs |
| `y6` | The guy | I'm... just a guy. | Kokoro |
| `s2` | Shrimp Detective | False advertising is a crime. | ElevenLabs |

The guy is `am_puck` .65 + `am_liam` .35, pushed (`vog.py`). Shrimp Detective is Vane, his own ElevenLabs voice, model `eleven_v4`, one take: `[dry, tired, deadpan] One gummy bear, please. [long pause] False advertising is a crime.`

## Credits

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The end card has this line. The words on the picture are set in Luckiest Guy (Apache 2.0, [licence](../../licenses/font-luckiestguy-Apache-2.0.txt)). `film/cover-3.png` is the draft title page of Volume 3, which is all rights reserved like the book. Everything else is in [CREDITS.md](../../CREDITS.md).
