"""docs.py FOLDER : writes README.md and SCRIPT.md of the film from the shot list and words.py"""
import bpy,sys; from shots import SHOTS,TOTAL,ID; import card as C, about as A; O=sys.argv[1]; F=f'{int(round(TOTAL))//60}:{int(round(TOTAL))%60:02d}'; S=C.SLUG; W=[s['id'] for s in SHOTS if 'beat' in s]
open(O+'/README.md','w').write(f'''# {C.TITLE}

{A.STORY}

Not on the playlist yet. This is the first finished cut. Watch it here: [{S}.mp4]({S}.mp4), {F}, 960x540.

## Set it up

```
python models/tools/setup_film.py {S}
cd workspace/{S}/film
python film.py board --shot S01
```

- Code: [`film/`](film/). The shot list is [`shots.py`](film/shots.py), the place and who lives in it [`place.py`](film/place.py), hands, seats, things in the air [`acting.py`](film/acting.py)
- Script and the words of the song: [SCRIPT.md](SCRIPT.md)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line, and one per singer
- The clock that everything keeps time to: [`beats.py`](film/beats.py). {A.CLOCK}
- The song: [`song.py`](film/song.py), sung with [`singer.py`](film/singer.py). [`songcheck.py`](film/songcheck.py) has two speech recognisers listen to it, [`hearmix.py`](film/hearmix.py) to the finished sound
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clip (CMU): 77_02
- No Poly Haven assets and no recorded sound effects: the set is made in code, and [`mix.py`](film/mix.py) makes every sound and all the music

## Voices

| Character | Lines | Voice |
|---|---|---|
{A.VOICES}

## Credits

On the last card:

- Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.
- People: MakeHuman (CC0). Animals: maxliebscher, animaJS (MIT).

Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

{len(SHOTS)} shots. From {W[0]} to {W[-1]} every shot is a whole number of beats long.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
'''+''.join(f"| {s['id']} | {s['name']} | {s['s']:.1f} | {s['what']} |\n" for s in SHOTS))
open(O+'/SCRIPT.md','w').write(f'''# {C.TITLE}, the script

A Cranberry Hills short, {F}. {len(SHOTS)} shots.

## The song

{A.SONG}

## Shot by shot

'''+''.join(f"**{i+1}. {s['name']}** ({s['size'].lower()}, {s['s']:.1f} s)\n\n{s['what']}\n\n"+''.join(f"*Subtitle:* [{x[0]}]\n\n" for x in s.get('sub',[])) for i,s in enumerate(SHOTS)))
