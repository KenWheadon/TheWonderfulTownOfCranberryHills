# Living Records, the song

Living Records is the record shop where you hear a song for the last time: once you have heard it there, you can never hear it again. Vice Principal Void from [Time Out](../../films/time-out/) runs it, and sings its song. The records on the shelves are alive and sing back. Please don't come on down.

Watch the music video: [Living Records](../../films/living-records/), 2:27. Listen: [living-records.mp3](living-records.mp3), 2:24.

The song keeps the shop's rule. The chorus has been heard, so it does not come back: the second time the needle is pulled off, and only the bass and the finger snaps are left where it was. The song she loved best is only silence. The last chorus is a new one, and is not finished either.

## The words

*The needle goes down. A small shop band.*

> *(spoken)* Welcome to Living Records. You may listen... once.
>
> Pick a record off the shelf.
> It will sing to you itself.
> Hold it close, and hear it spin.
> That's the last time. Breathe it in.
>
> **Living Records! Living Records!**
> Every song's a last goodbye.
> **Living Records! Living Records!**
> Hear it once, and let it die.
> Please don't come on down!
> Please don't come on down!
>
> *(the records hum the tune. The band stops)*
> *(spoken)* We do not hum.
>
> All our songs are classics here.
> So they say. It isn't clear.
> No one living can recall
> even one song. None at all.
>
> **Living...** *(scratch)*
> *(spoken)* No. You have heard that one.
> *(the band plays the chorus without it)*
> *(spoken)* It was lovely.
>
> I had one I loved the best.
> Played it once, like all the rest.
> Now I'll sing you all I know:
> *(nothing)*
> *(spoken)* Beautiful.
>
> Here's a new one. Hold on tight.
> It will not be here tonight.
> **Living Records, turn around!**
> **Please, oh please, don't come on down!**
> Once you've heard it, it is gone.
> So we do not sing a... *(scratch)*
>
> *(spoken)* You have now heard this song.
> Thank you... for not coming.

Bold: the records sing too. The idea, the shop and "Please don't come on down" are Ken Wheadon's. The other words and the tune are Claude's draft.

## How it is made

| File | What it does |
|---|---|
| [`score.py`](score.py) | Every note, syllable, chord and spoken line. 13 pictures a beat (24 a second), so a film can be cut to it. D minor, F major, then G major |
| [`sing.py`](sing.py) | Sings it with Kokoro and [`singer.py`](../../films/time-out/film/singer.py) from Time Out. Writes [`vo/`](vo/), one file per singer and spoken line, and the syllable times for lips in [`words.json`](words.json) |
| [`mix.py`](mix.py) | Plays every instrument in code and makes the finished song |
| [`hear.py`](hear.py) | Two speech recognisers write down every line of the finished song |

```
pip install kokoro-onnx numpy scipy pyworld "setuptools<80" sherpa-onnx
python sing.py KOKORO_FOLDER && python mix.py out/mix.wav && python hear.py out/mix.wav
```

Times in `words.json` count from beat 0. In the finished song that is 3.2 seconds in (`PRE`). The film starts a beat earlier: run `mix.py` with `FILM=` the film's `film` folder and `PRE` is 3.25 seconds, 78 pictures, and the sounds of the film are in it.

| Singer | Voice |
|---|---|
| Vice Principal Void | Kokoro, half `bf_emma`, half `bm_lewis`, with the same voice an octave lower under it, as in Time Out |
| The records | Kokoro: `af_heart`; `af_bella+bf_lily`; `am_liam+am_michael`; `am_onyx+bm_lewis` |
