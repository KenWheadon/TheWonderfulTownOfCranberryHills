# Red-Handed

The law says you have to be caught red handed. The Cheeto Clown has pulled every rug in town, and his hands are orange. So the police arrest a red carpet, and then a cook with sauce on his hands, while he helps them look for whoever keeps leaving orange handprints on his new rugs. Then he runs out of Cheetos and opens the emergency bag, which is HOT, and red.

Not on the playlist yet. This is a light preview for notes: [red-handed-preview.mp4](red-handed-preview.mp4), 2:22, 640x360. The full version is not rendered.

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

43 shots, then black with one crunch in it, and the title.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | They wait | 3.2 | Two officers wait to cross. The light shows a red hand. Across the road, Granny stands on her rug, and a clown is coming. |
| S02 | A rug | 2.9 | The clown never stops eating. He looks down. "Ooh! A rug!" He takes hold of the end of it. |
| S03 | Pulled | 2.7 | He pulls. Granny goes up, and then she goes down. "He's pulling her rug." |
| S04 | There goes my rug | 2.7 | Granny, on the ground. "There goes my rug." Behind her the clown walks off with it, and touches everything. |
| S05 | So we wait | 3.8 | The officers have seen everything. "Red hand." There is not one car. "So, we wait." |
| S06 | The red hand | 2.4 | The red hand. They look at it for a while. Ding: a little white man. |
| S07 | Who pulled your rug? | 2.9 | They cross when it says so. Every door, window and stone has an orange hand on it. "Ma'am. Who pulled your rug?" |
| S08 | That clown | 2.5 | Granny does not need to look. "That clown." He is right there. He has the rug under his arm. |
| S09 | Show us your hands | 3.6 | "Sir. Show us your hands." He holds them up. They could not be more orange. |
| S10 | That's orange | 2.6 | The officer has a colour chart. RED. ORANGE. YELLOW. She holds it next to his hand. "That's orange." |
| S11 | Free to go | 5.7 | "The law says, red handed. You're free to go." The clown is moved. "I hope you catch him!" He pats the officer on the chest, and that stays there for the rest of the film. |
| S12 | My very own rug | 2.9 | Round the corner he rolls it out and sits on it. "Finally! My very own rug!" |
| S13 | Somebody got orange on it | 3.1 | He lifts his hand. There is an orange hand under it. They are everywhere. "Hey! Somebody got orange on it!" |
| S14 | He ruined it | 4.0 | Granny gets her rug back. "Here. He ruined it." "Thank you, dear." |
| S15 | Not yet | 3.6 | The bag is empty. He reaches into his wig and takes out a red one: HOT. EMERGENCY ONLY. He thinks about it. "Not yet." It goes back in. |
| S16 | My carpet | 3.6 | The Zebra comes home. "This, is my carpet." It is red, it is his, and the clown has the other end. "I need a clean rug." |
| S17 | Pulled again | 1.7 | He pulls. A zebra in a fur coat goes up feet first. |
| S18 | Still orange | 4.4 | The officers are there at once. The clown knows the way this goes. "Still orange." Then the chart finds the carpet. "That is red." |
| S19 | Under arrest | 2.9 | The carpet stands up straight, in handcuffs. "Carpet, you are under arrest." |
| S20 | Where it's going | 3.9 | "That is my carpet!" "Not where it's going." |
| S21 | An honest rug | 3.0 | No rug. Just him and a bag. "I need an honest rug." And there it is: WELCOME. |
| S22 | Fresh sauce | 2.1 | Tony's cook is on his own doormat with a pot. "Fresh sauce!" A pair of orange hands comes in at the bottom. |
| S23 | And again | 1.5 | Up goes the mat, up goes the pot, up goes the cook. |
| S24 | He took my mat | 2.2 | He sits up in it. "He took my mat!" Both hands in the air, and both of them red. |
| S25 | That's red | 2.0 | The chart comes in next to one of them. "That's red." |
| S26 | Red handed | 5.0 | "Red handed." Click. "It's only sauce!" "It's red." |
| S27 | You got him | 1.9 | The clown, with a doormat under his arm, has never been so relieved. "You got him!" |
| S28 | My rug is safe | 3.6 | He sits down with it. "My rug is safe." He gives it a pat. He looks. There is an orange hand. |
| S29 | Still out there | 2.4 | He looks up at the whole street. "He's still out there!" |
| S30 | He did it again | 4.3 | The same crossing, the same red hand, and more people behind it: the cook is chained to the carpet. "He did it again!" "We'll get him, sir." |
| S31 | Emergency | 5.1 | "Oh no. Empty." Into the wig, and out comes the red one: HOT. "Emergency bag." |
| S32 | Hot | 4.2 | Crunch. His fingers go from orange to red. "Oh! Hot! Hot! Hot!" He notices his tongue. He does not notice his hands. |
| S33 | Just look at it | 3.1 | He holds up the mat for the officers. "Just look at it!" He slaps it. His hand comes off. Next to the orange ones is a new one, and it is red. |
| S34 | That's red | 2.9 | The chart comes in beside the print. RED. Nobody says anything. She says it anyway: "That's red." |
| S35 | It was me | 4.7 | He looks at the print. He looks at his hand. The smile goes, one side at a time. "It was... me?" |
| S36 | He runs | 1.2 | Everybody looks at him. He runs. |
| S37 | It says walk | 2.3 | Nobody chases him. There is a red hand. Ding. "It says walk." |
| S38 | They walk | 2.3 | So they walk: two officers, a cook and a carpet. |
| S39 | Stop | 2.4 | Halfway across he turns round and puts up his hand. "Stop!" It is a red hand. They stop. |
| S40 | Red hand | 1.3 | His hand, exactly as big as the light was. |
| S41 | So we wait | 4.2 | One foot in the air, all of them. The carpet too. "Red hand." "So, we wait." |
| S42 | He is hungry | 5.6 | It works. He looks at his hand. He looks at his bag. His hand goes down for one: crunch. They walk. Up. They stop. Down: crunch. They walk. Up. |
| S43 | One more | 5.2 | They are a hand away from him. The hand is up. The bag is open. He looks at them. He looks at the bag. His hand begins to shake. |
