# Doctor's Orders: where it stands

**Status, Dec 30: almost good. It just needs a bit more of a polish** (the Creator's words, after watching the light preview). Not published, not on the playlist, no full render yet.

The cut to start from is [doctors-orders-preview.mp4](doctors-orders-preview.mp4): 35 shots, 1:26, 640x360.

## What to polish

The Creator named no particular shot or line, so ask before changing the story. These are the builder's own guesses, not the Creator's notes:

- **Sound.** Nobody has listened to it by ear. A speech recogniser understood every line, except that "Timber!" (S10) came out as "The timber". Listen to that one first, then to the balance of music, effects and voices.
- **S10.** The doctor stands in front of the page, so CUT DOWN can't be read while the palm falls.
- **Picture.** The preview is drawn at 3 samples in 640x360. Grain and soft edges come from that, and go away in the full render.

## Make a new light preview

```
python models/tools/setup_film.py doctors-orders
cd workspace/doctors-orders/film
python film.py board --shot S10                                       # look at a shot first
MB=2 GB=1 python film.py draft --shot S10 --res 640x360 --spp 3       # its moving pictures
python mix.py ../out/mix.wav                                          # voices, effects, music
BR=850 python join.py ../out/doctors-orders-preview.mp4               # needs the pictures of all 35 shots
```

The finished pictures are not in the repo, so the first join needs `draft` for every shot once (2,066 pictures). Shots, lines and timing are in [`film/shots.py`](film/shots.py), and how it was built is in [`film/README.md`](film/README.md).

The full render waits for the Creator's yes.
