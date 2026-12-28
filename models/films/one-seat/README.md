# One Seat

Three llamas stand on each other to go to the cinema on one ticket.

Episode 31 in the [wiki](../../../wiki/README.md): [31. Llama stack](https://www.youtube.com/watch?v=Ax0_5aBV_rc&list=PLNmQumVO6xuE). Length 1:00.

## Set it up

```
python models/tools/setup_avatar_film.py one-seat
```

The tool prints the commands for one test picture. How these films work is in the [avatar film guide](../../AVATAR-FILMS.md).

- Code: [`film/`](film/). The shots are the functions at the end of [`film.py`](film/film.py)
- Storyboard, from the finished film: [storyboard.jpg](storyboard.jpg)
- Voices ([Kokoro](../../VOICES.md#voices-made-with-kokoro)): Top llama `am_michael`, middle `am_puck`, bottom `am_onyx`, Deb `af_kore`, the giraffe `bm_george`
- Voice recordings: [`vo/`](vo/), one file per line, with words and lengths in [`lines.json`](vo/lines.json)
- Look tests and reference pictures: [`stills/`](stills/)

The whole film, from `workspace/one-seat/s`:

```
bash go.sh 3600         # seconds, in the background; repeat until all pictures are there
../v/bin/python audio.py
cd ..; ffmpeg -framerate 24 -i fr/%05d.jpg -i mix.wav -pix_fmt yuv420p -crf 18 -c:a aac -b:a 192k -shortest film.mp4
```

The film posters in the lobby are in [`posters/`](posters/). They are pictures from the other films.

## Script

*A cinema lobby. Three llamas in sequin tracksuits walk in, standing on each other's backs: TOP in pink, MIDDLE in gold, BOTTOM in teal.*

**TOP:** Okay. Everybody act like one llama.

**BOTTOM:** I'm doing most of it.

*DEB is at the box office.*

**DEB:** Next.

**TOP:** Hello. One ticket for Spaghetti Hands Two, please.

*Deb looks up. And up.*

**DEB:** That's three tickets.

**TOP:** No, no. One.

**DEB:** There are three of you.

**TOP:** But we're only going to take up the one seat!

**DEB:** It's per llama.

*The price board: LLAMA $12 (EACH).*

**MIDDLE:** It does say each.

**TOP:** Whose side are you on?

**MIDDLE:** I'm on his back.

**BOTTOM:** I can't even see the movie. I'm the legs.

**TOP:** Watch this. One seat.

*The whole stack climbs onto one small red seat.*

**TOP:** See? One seat.

*We watch Deb's face. A crash. Sequins drift past her.*

**DEB:** So. Three tickets.

*The llamas lie in a heap. A GIRAFFE steps up to the window.*

**GIRAFFE:** One, please.

**DEB:** Twelve dollars. Enjoy the movie.

**TOP:** That is at least two llamas.
