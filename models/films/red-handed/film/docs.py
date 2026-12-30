"""docs.py FOLDER : writes README.md and SCRIPT.md of the film from the shot list"""
import bpy,sys; from shots import SHOTS,TOTAL; from voices import L; O=sys.argv[1]; F=f'{int(round(TOTAL))//60}:{int(round(TOTAL))%60:02d}'
NAME=dict(c='CHEETO CLOWN',k='OFFICER',j='HIS PARTNER',g='GRANNY',z='THE ZEBRA',o="TONY'S COOK")
open(O+'/README.md','w').write(f'''# Red-Handed

The law says you have to be caught red handed. The Cheeto Clown has pulled every rug in town, and his hands are orange. So the police arrest a red carpet, and then a cook with sauce on his hands, while he helps them look for whoever keeps leaving orange handprints on his new rugs. Then he runs out of Cheetos and opens the emergency bag, which is HOT, and red.

Not on the playlist yet. This is a light preview for notes: [red-handed-preview.mp4](red-handed-preview.mp4), {F}, 640x360. The full version is not rendered.

## Set it up

```
python models/tools/setup_film.py red-handed
cd workspace/red-handed/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py)
- Script: [SCRIPT.md](SCRIPT.md)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line. The first letter of a file is who says it
- Everything made for this film, the handprints, the crossing light, the colour chart, the carpet in handcuffs, the two bags: [`rh.py`](film/rh.py)
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clips (CMU): 07_01 (a walk), 09_01 (a run), 77_02 (standing)
- Four small street textures (Poly Haven, CC0) travel along in [`dl/`](dl/). No recorded sound effects: [`mix.py`](film/mix.py) makes every sound and all the music

## Voices

All of them are Kokoro, the free voices, made by [`voices.py`](film/voices.py).

| Character | Lines | Voice |
|---|---|---|
| Cheeto Clown | `c_*` | half `am_adam`, half `am_puck` |
| The officer | `k_*` | `am_eric`, a little higher |
| His partner, with the colour chart | `j_*` | half `af_sky`, half `bf_lily` |
| Granny | `g_*` | half `am_echo`, half `am_santa`, higher |
| The Zebra | `z_*` | `bm_lewis`, a little higher |
| Tony's cook | `o_*` | half `am_fenrir`, half `am_onyx`, a little lower |

## Credits

On the end card:

- Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.
- People: MakeHuman (CC0). Voices: Kokoro.

Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

{len(SHOTS)} shots, then black with one crunch in it, and the title.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
'''+'\n'.join(f"| {s['id']} | {s['name']} | {s['s']:.1f} | {s['what']} |" for s in SHOTS)+'\n')
PART={1:'1. The law waits',7:'2. Orange is not red',12:'3. Somebody ruined it',16:'4. The red carpet',21:'5. An honest rug',30:'6. The emergency bag',39:'7. Red hand'}
o=[f'''# Red-Handed, the script

A Cranberry Hills short, {F}. {len(SHOTS)} shots.

The law in this town goes by colour. A red hand on the crossing light means wait, and the police wait while a rug is stolen in front of them. "Red handed" means red. Everything after that is somebody taking a colour at its word.
''']
for i,s in enumerate(SHOTS,1):
    if i in PART: o.append(f'## {PART[i]}\n')
    o.append(f"**{i}. {s['name']}** ({s['size'][0].lower()+s['size'][1:]}, {s['s']:.1f} s)\n\n{s['what']}\n"); o+=[f"{NAME[n[0]]}: {L[n][0]}\n" for n,_ in s.get('vo',[])]
o.append('''**Black** (1.4 s)

CRUNCH. Footsteps.

**The title** (3.4 s)

A clean colour chart of a card. Orange hands arrive on it, one by one, and then a red one. RED-HANDED, starring the Cheeto Clown.
''')
open(O+'/SCRIPT.md','w').write('\n'.join(o)); print('ok')
