# Bear Trap

Dry Eye Eel comes through the wall of the Gummy Bear Emporium again. This time the guy has put one gummy bear on a cushion, with a cage over it. To get out, Dry Eye Eel has a very long neck, a love of gummy bears, and his imagination: he thinks of a gummy bear, and says what flavor it is.

The idea is Ken's. The storyboard was approved on Jan 2, 2027. Not on the playlist yet. Watch it here: [bear-trap.mp4](bear-trap.mp4), 1:36, 960x540.

## Set it up

```
python models/tools/setup_film.py bear-trap
python models/tools/setup_avatar_film.py blind-spot
cd workspace/bear-trap
film/b.sh trap S07
```

Dry Eye Eel comes from the [avatar films](../../AVATAR-FILMS.md), so nearly every shot needs the second line, in the same `workspace/` folder, or `AVATAR_WS` set to where that is.

- Code: [`film/`](film/), shot list in [`shots_trap.py`](film/shots_trap.py)
- Script: [SCRIPT.md](SCRIPT.md)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line
- Word timings: [`words.json`](film/words.json)
- The cage, the lock and key, the cushion, the last jar, the stool, the rope, and the place where thought-up gummy bears live: [`trap.py`](film/trap.py)
- The shop, the hole, the poster and the guy, from the [Gummy Bear Emporium commercial](../gummy-bear-emporium/): [`gum.py`](film/gum.py)
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clip (CMU): 77_02 for standing
- No recorded sound effects: [`mix3.py`](film/mix3.py) and [`score_trap.py`](film/score_trap.py) make every sound and all the music

## Lore

- The guy still has not noticed the hole. He has noticed that the eel gets in.
- Thinking of a gummy bear is from Dry Eye Eel's [first film](../dry-eye-eel/): when there are none, he thinks about one, cherry, and eats that. Here it turns out that other people can learn it.
- Dry Eye Eel pays nobody and hurts nobody. He leaves the guy with an empty shop, and a way to have a gummy bear that nobody can steal.
- Green is not a flavor.
- The poster for Tracksuit Suits still says WE HEARD NOTHING.

The words are drafts by Claude, for Ken to change.

## Voices

Both made with [Kokoro](../../VOICES.md#voices-made-with-kokoro), as in their other films.

| Character | Lines | Voice |
|---|---|---|
| Dry Eye Eel | `e1` to `e13` | `bm_lewis`, .68 to .82, 1.3 semitones down |
| A guy | `y1` to `y17` | `am_puck` .65 + `am_liam` .35, pushed |

The levels are checked, and two speech recognisers listened to every line, but nobody had listened to the film when it was put here.

## Credits

On the end card: motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The words on the picture are set in Luckiest Guy (Apache 2.0, [licence](../../licenses/font-luckiestguy-Apache-2.0.txt)). Everything else is in [CREDITS.md](../../CREDITS.md).
