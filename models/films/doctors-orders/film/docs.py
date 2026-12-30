"""docs.py FOLDER : writes README.md and SCRIPT.md of the film from the shot list, voices.py and about.py"""
import bpy,sys; from shots import SHOTS,TOTAL; import card as C, about as A; from voices import L; O=sys.argv[1]; T=int(round(TOTAL)); F=f'{T//60}:{T%60:02d}'; S=C.SLUG; WHO=dict(c='CHEETO CLOWN',d='DOCTOR')
open(O+'/README.md','w').write(f'''# {C.TITLE}

{A.STORY}

Not on the playlist yet. A light preview for review is in the folder: [{S}-preview.mp4]({S}-preview.mp4), {F}, 640x360. The full render waits for the Creator's yes.

## Set it up

```
python models/tools/setup_film.py {S}
cd workspace/{S}/film
python film.py board --shot S01
```

- Code: [`film/`](film/). The shot list is [`shots.py`](film/shots.py), the room and everything in it [`orders.py`](film/orders.py), the clown after he got in shape [`triangle.py`](film/triangle.py)
- Script: [SCRIPT.md](SCRIPT.md)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line, made by [`voices.py`](film/voices.py)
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

| Shot | Name | Seconds | What happens |
|---|---|---|---|
'''+''.join(f"| {s['id']} | {s['name']} | {s['s']:.1f} | {s['what']} |\n" for s in SHOTS))
open(O+'/SCRIPT.md','w').write(f'''# {C.TITLE}, the script

A Cranberry Hills short, {F}. {len(SHOTS)} shots, one room, two people and a goat.

**What he wants:** his Cheetos back. The bag hangs behind glass, over his shoulder, in nearly every shot.

**How every joke is built:** the order is on the flip chart in big letters and the doctor says it. What the clown needs for it (a palm, ten pounds, a poster of shapes, a curtain) has been in the room since the first shot. He does exactly what it says. The doctor looks, and ticks the box.

**The goat:** eats a magazine, then the palm, then a corner of the clown.

'''+''.join(f"**{i+1}. {s['name']}** ({s['size'].lower()}, {s['s']:.1f} s)\n\n{s['what']}\n\n"+''.join(f"> {WHO[n[0]]}: {L[n][0]}\n\n" for n,_ in s.get('vo',[])) for i,s in enumerate(SHOTS)))
