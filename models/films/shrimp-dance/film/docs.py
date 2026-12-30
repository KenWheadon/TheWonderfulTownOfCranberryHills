"""docs.py FOLDER : writes README.md and SCRIPT.md of the film from the shot list"""
import bpy,sys; from shots import SHOTS,TOTAL; O=sys.argv[1]; F=f'{int(round(TOTAL))//60}:{int(round(TOTAL))%60:02d}'
open(O+'/README.md','w').write(f'''# The Shrimp Dance

Shrimp Detective tapes a poster over a sign at a bus stop and tries to start a dance craze. The calls of his dance are the things he shouts at suspects anyway, so everybody he stops joins in. Then the poster falls off, and the sign says NO LOITERING.

Not on the playlist yet. This is the first finished cut. Watch it here: [shrimp-dance.mp4](shrimp-dance.mp4), {F}, 960x540.

## Set it up

```
python models/tools/setup_film.py shrimp-dance
cd workspace/shrimp-dance/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py)
- Script and the words of the song: [SCRIPT.md](SCRIPT.md)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line, and one per singer. `vo/master` has Shrimp Detective's lines as one recording, cut by [`cutvo.py`](film/cutvo.py)
- The clock that everything keeps time to: [`beats.py`](film/beats.py). 11 pictures a beat, about 131 beats a minute
- The song: [`song.py`](film/song.py) sings and shouts, [`songcheck.py`](film/songcheck.py) has two speech recognisers listen to it
- The steps, for any `Actor`: [`dance.py`](film/dance.py)
- The bus stop, the sign, the poster that comes off, the boombox and the manhole: [`place.py`](film/place.py)
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clip (CMU): 77_02
- No Poly Haven assets and no recorded sound effects: the set is made in code, and [`mix.py`](film/mix.py) makes every sound and all the music

## Voices

| Character | Lines | Voice |
|---|---|---|
| Shrimp Detective | `s_*` | ElevenLabs, Vane, `cymHWdiF8WjUCg6vvFxx` |
| Mr. Noon | `n1`, `n2` | Kokoro, half `am_fenrir`, half `am_onyx`, a little lower |
| Doreen | `d_thanks`, `d_song` | Kokoro, half `af_sarah`, half `af_kore`; a little lower when she speaks |
| Cheeto Clown, singing | `c_song` | Kokoro, half `am_adam`, half `am_puck` |
| Pig Man, singing | `p_song` | Kokoro, half `am_eric`, half `am_liam` |
| Manhole Man, singing | `m_song` | Kokoro, half `am_onyx`, half `am_santa` |
| Eye Witness, singing | `w_song` | Kokoro, half `af_nicole`, half `am_puck` |
| The mime | | None. He sings every word and nothing comes out |
| Blind Cyclops | | None. It comes out as pastrami |

## Credits

On the end card:

- Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.
- People: MakeHuman (CC0). Animals: maxliebscher, animaJS (MIT).

Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

{len(SHOTS)} shots. From S04 to S27 every shot is a whole number of beats long.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
'''+''.join(f"| {s['id']} | {s['name']} | {s['s']:.1f} | {s['what']} |\n" for s in SHOTS))
open(O+'/SCRIPT.md','w').write(f'''# The Shrimp Dance, the script

A Cranberry Hills short, {F}. {len(SHOTS)} shots.

## The song

He calls, and the crowd answers. The calls are what he shouts at suspects, and the chorus is loitering set to music.

**The calls**

- Hands up! (Hands up!)
- Get down! (Get down!)
- Little legs! (Little legs!)
- Step back! (Step back!)

**The chorus**

- Shrimp, shrimp, do the shrimp dance!
- Nowhere to go, nowhere to be!
- Shrimp, shrimp, do the shrimp dance!
- Stand around with me!

**The verse he did not write**

- Move along! (Move along!)
- That's not in the song! (Not in the song!)
- Sorry! (Sorry!)
- Loitering! (Loitering!)

## Shot by shot

'''+''.join(f"**{i+1}. {s['name']}** ({s['size'].lower()}, {s['s']:.1f} s)\n\n{s['what']}\n\n" for i,s in enumerate(SHOTS)))
