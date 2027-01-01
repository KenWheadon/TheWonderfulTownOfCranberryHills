# One Bomb

Main Street is on fire, and a man has one giant bomb left. Everybody wants to be blown up. He can't decide, so he sings about it, all the way past a shop called BOMBS.

Watch it here: [one-bomb.mp4](one-bomb.mp4), 1:40, 768x432. Ken is happy with this version as it is ("pure gold"), so no full-quality version is needed.

With the people of [Job Security](../job-security/), Todd and Nana from [Return Window](../return-window/) and the Moray Eel, who exploded in [Shell Company](../shell-company/). New: the man, and the building that shouts.

## To do later

Ken asked for this, but not right away. Nobody has done it yet.

- [ ] Review everything that was done for this film, and write serious notes on why it works, for [STORY-GUIDE.md](../../../STORY-GUIDE.md). What he named himself: the different characters, the tie-ins to other films (the Moray Eel having exploded once), nobody being afraid, and the fire department being part of it.
- [ ] Add the film to [CODE-INDEX.md](../../CODE-INDEX.md) (`python models/tools/code_index.py`), [sources/scripts.md](../../../sources/scripts.md) and the [wiki](../../../wiki/README.md).

## The song

The words are Ken's idea: one bomb, so many things to blow up, "I can't do it", "Ooh, what should I do?" 144 beats a minute, so a beat is exactly 10 pictures. [`beats.py`](film/beats.py) holds words and notes. [`song.py`](film/song.py) lets Kokoro say whole phrases, stretches them so that the vowels land on the beat, and moves the pitch with WORLD. Syllable by syllable could not be understood.

## Set it up

```
python models/tools/setup_film.py one-bomb
cd workspace/one-bomb/film
python film.py board --shot S10
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py), the man, his bomb, the BOMBS shop and the talking building in [`bombman.py`](film/bombman.py)
- Storyboard: [storyboard.jpg](storyboard.jpg), or to read on a phone [storyboard.pdf](storyboard.pdf)
- Recordings: [`vo/`](vo/), one file per line, and one `_song` file per singer. The man is Kokoro `am_liam+am_adam`, the building `am_onyx+am_santa`; everybody else has their ElevenLabs voice ([`lines_rec.py`](film/lines_rec.py))
- Word timings for lip sync: [`words.json`](film/words.json)
- The song itself: [`song.npz`](film/song.npz)
- `part.sh SECONDS` renders what is missing, `join.sh` adds title, end card and sound
