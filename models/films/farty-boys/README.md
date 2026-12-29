# Farty Boys

The police finally tell the noisy man about the noise complaint. He has written a song. By the second verse the officers are twerking, and Shrimp Detective arrives to complain about the noise.

A bonus film with the people of [Noise Complaint](../noise-complaint/). Not on the playlist yet. Watch it here: [farty-boys.mp4](farty-boys.mp4), 1:24, 768x432.

The words of the song are Ken's. The melody, the beat, the spoken lines and the sign are drafts for him to change.

There is also a comic of it: [farty-boys-bonus.pdf](../../manga/farty-boys-bonus.pdf).

## The song

> I'm a farty boy, you a farty boy, we're all farty boys, yeah,
> we like to farty, we're the boys, woo, we're the boys,
> farty farty farty boys.

Three times: first the noisy man alone, then with both officers, then with everybody. 120 beats a minute, C major. Kokoro cannot sing, so [`song.py`](film/song.py) has it say each syllable and puts the syllable on its note and its beat with WORLD. It sounds like a robot with autotune, not like a singer. How to write another one: [VOICES.md](../../VOICES.md#a-song).

## Set it up

```
python models/tools/setup_film.py farty-boys
cd workspace/farty-boys/film
python film.py board --shot S13
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Spoken lines and voice settings: [`lines.py`](film/lines.py). Recordings: [`vo/`](vo/), one file per line, and one `_song` file per singer
- Word timings for lip sync: [`words.json`](film/words.json)
- Dance steps, twerking included: [`moves.py`](film/moves.py)
- The band and all the music: [`mix.py`](film/mix.py). The bass is a tuba that farts
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clip (CMU): 16_15. Everything else is danced by `moves.py`
- Poly Haven assets: the same as [Noise Complaint](../noise-complaint/README.md), and `setup_film.py` gets them

## Voices

All recorded [with Kokoro](../../VOICES.md#record-a-new-line). Lift raises only the pitch, and song makes the melody of the sentence wider.

| Character | Lines | Kokoro voice | Speed | Pitch | Lift | Song |
|---|---|---|---|---|---|---|
| The noisy man | `n0`, `n1`, sings | `am_puck+am_fenrir` | 0.95 | 1 | 1.5 | 1.2 |
| First officer | `k1`, `k2`, `k3`, sings | `am_eric` | 1.12 | 1 | 3 | 1.25 |
| Second officer | sings | `af_sky+bf_lily` | | | | |
| Shrimp Detective | `s1`, `s2` | `am_michael` | 0.9 | -1 | 0 | 1 |
| Everybody else in the last verse | sing | `am_michael`, `bm_george`, `af_bella`, `am_santa` | | | | |

## Credits

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The last shot has this line. Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

29 shots.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | Exactly as loud | 3.0 | The noisy man, exactly as loud as ever. "WOOOO! LOUDER!" Two cops hold their ears. |
| S02 | A noise complaint | 2.5 | "Sir, there's been a noise complaint!" |
| S03 | But I wrote a song | 3.5 | Everything stops. He is very proud. "But I wrote a song! It's called, Farty Boys." |
| S04 | One verse | 2.5 | They look at each other. This is a matter of procedure. "One verse." |
| S05 | Four clicks | 2.0 | Sticks in the air. Click, click, click, click. "I'm a..." |
| S06 | I am a farty boy | 4.0 | "I'm a farty boy, you a farty boy." The stick points at them. |
| S07 | We are all | 2.0 | "We're all farty boys." The police are not. Arms folded. |
| S08 | Yeah | 2.0 | "Yeah." |
| S09 | One shoe | 2.0 | "We like to farty." A police shoe is tapping. It is not his. |
| S10 | Woo | 2.0 | "We're the boys." It gets out of him: "WOO!" He covers his mouth. She has heard it. |
| S11 | Procedure | 4.0 | "We're the boys." Arms still folded. "Farty farty farty boys." The hips have resigned from the police. |
| S12 | Two verses | 4.0 | "I'm a farty boy, you a farty boy." Two police officers, one routine. |
| S13 | All of them | 2.0 | "We're all farty boys." They mean it. |
| S14 | Patrol car | 2.0 | "Yeah." The police car does it too. |
| S15 | We like to | 4.0 | "We like to farty, we're the boys, WOO!" Hands on the knees. Nobody smiles. This is work. |
| S16 | Farty farty farty | 4.0 | "We're the boys! Farty farty farty boys!" Him in the middle, one officer on each side. |
| S17 | He arrives | 3.0 | Shrimp Detective walks in out of the dark. "There's been a noise complaint." |
| S18 | Handling it | 2.5 | They do not stop. "We know. We're handling it." |
| S19 | The tail | 2.5 | His face disapproves. His tail does not. |
| S20 | Everybody | 4.0 | "I'm a farty boy, you a farty boy." The sign has changed. So has the drum. The neighbours who complained are here. |
| S21 | The librarian | 2.0 | "We're all farty boys." The librarian. The mime, without a sound. |
| S22 | Her solo | 2.0 | "Yeah!" She has waited eleven years for this. |
| S23 | Not him | 4.0 | "We like to farty, we're the boys, WOO!" Shrimp Detective stands in the middle and does nothing. The tail is having a lovely time. |
| S24 | One long night | 2.0 | "We're the boys!" |
| S25 | Boys | 2.0 | "Farty farty farty BOYS." Everybody hits the last note. |
| S26 | Quiet | 3.0 | Nobody moves. Nobody breathes. Then somebody does. Pffft. |
| S27 | Everybody looks | 2.0 | Every head turns. Slowly, and all the same way. |
| S28 | Withdrawn | 5.0 | He thinks about the law for some time. "I'd like to withdraw the complaint." |
| S29 | Farty Boys | 4.5 | The title, written in spaghetti on a checked tablecloth. |
