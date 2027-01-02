"""docs.py FOLDER : writes README.md and SCRIPT.md of the film from the shot list and words.json"""
import bpy,sys,json,os; from shots import FILM as SHOTS,TOTAL; import card as C, about as A, voices as VC; O=sys.argv[1]; F=f'{int(round(TOTAL))//60}:{int(round(TOTAL))%60:02d}'; S=C.SLUG
WHO=dict(t='Taco Shoes Guy',m='Man',b='Bro',d='Dude',f='Fat Rat'); T=dict(t_sick='Yeah! Whoa! These jumps are SICK! Woo!',t_triple='Woohoo! TRIPLE HALF PIPE FLIP!',t_cow='COW!',t_sow='SOW!',t_simple='Simple do.',t_magic="Yeah! CAN'T STOP THE MAGIC!",t_tuesday='REVERSE TUESDAY!',t_oh='...The magic.',t_again="CAN'T! STOP! THE MAGIC!",t_far='Woohoo! Yeah!'); say=lambda n:T.get(n) or ' '.join(p for p in VC.LINES[n][0] if isinstance(p,str))
open(O+'/README.md','w').write(f'''# {C.TITLE}

{A.STORY}

Not on the playlist yet. Watch it here: [{S}.mp4]({S}.mp4), {F}, 1280x720.

## Set it up

```
python models/tools/setup_film.py {S}
cd workspace/{S}/film
python film.py board --shot S01
```

- Code: [`film/`](film/). The shot list is [`shots.py`](film/shots.py), the skate park and the three skaters [`place.py`](film/place.py), what he does in the half-pipe and what falls out of his shoes [`skate.py`](film/skate.py), the small rats [`rats.py`](film/rats.py), things that happen once, like a wave of rats or a cloud of dust [`props_.py`](film/props_.py), Fat Rat [`rat.py`](film/rat.py)
- Script: [SCRIPT.md](SCRIPT.md)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line, cut and made by [`voices.py`](film/voices.py). [`hearlines.py`](film/hearlines.py) has two speech recognisers listen to them, alone or in the finished sound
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
- People: MakeHuman (CC0).

Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

{len(SHOTS)} shots.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
'''+''.join(f"| {s['id']} | {s['name']} | {s['s']:.1f} | {s['what']} |\n" for s in SHOTS))
open(O+'/SCRIPT.md','w').write(f'''# {C.TITLE}, the script

A Cranberry Hills short, {F}. {len(SHOTS)} shots.

'''+''.join(f"**{i+1}. {s['name']}** ({s['size'].lower()}, {s['s']:.1f} s)\n\n{s['what']}\n\n"+''.join(f"*Subtitle:* [{x[0]}]\n\n" for x in s.get('sub',[]))+''.join(f"{WHO[n[0]]}: \"{say(n)}\"\n\n" for n,_ in s.get('vo',[])) for i,s in enumerate(SHOTS)))
