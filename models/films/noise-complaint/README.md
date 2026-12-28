# Noise Complaint

Shrimp Detective follows up on four hundred noise complaints, and then goes by looks. When he meets a man who really is far too loud, he is out of bullets.

This is a first draft, not yet published. Watch it here: [noise-complaint-draft.mp4](noise-complaint-draft.mp4), 2:40, 768x432.

## Set it up

```
python models/tools/setup_film.py noise-complaint
cd workspace/noise-complaint/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line; the uncut takes are in [`vo/raw/`](vo/raw/)
- Word timings for lip sync: [`words.json`](film/words.json)
- Notes from the build: [`film/README.md`](film/README.md)
- The new people, props, library, police car and one-man band: [`noise.py`](film/noise.py)
- Motion capture clips (CMU): 16_15, 37_01, 77_02, 88_06
- Poly Haven assets it can load: kloofendal_48d_partly_cloudy_puresky, wide_street_01, GreenChair_01, brass_candleholders, ceramic_vase_01, chemistry_set, desk_lamp_arm_01, dining_chair_02, drawer_cabinet, fancy_picture_frame_01, fern_02, fire_hydrant, jacaranda_tree, medical_box, metal_office_desk, metal_trash_can, mid_century_lounge_chair, office_notepads, ornate_mirror_01, painted_wooden_cabinet, planter_box_01, shrub_03, standing_picture_frame_01, street_lamp_01, trashbag, tree_small_02, utility_box_01, vintage_cabinet_01, vintage_day_bed, wall_clock, water_manhole_cover, wooden_bookshelf_worn, brushed_concrete, clean_asphalt, concrete_pavement, concrete_pavement_02, red_brick, wood_floor, worn_asphalt

The three new sound effects are `bongos`, `chaos` (the noisy man's din) and `reload`. Like the others they are not in this repository, see [SOUNDS.md](../../SOUNDS.md).

## Voices

| Character | Lines | ElevenLabs voice id |
|---|---|---|
| Shrimp Detective | `s` and `v` | `cymHWdiF8WjUCg6vvFxx` |
| Bongo player | `b1` | not kept |
| Woman with the chips | `c1` | not kept |
| The man who looks loud | `u1` | not kept |
| Man with the baguette | `p1` | not kept |
| First officer | `k1` to `k4` | not kept |
| Second officer | `j1`, `j2` | not kept |
| The noisy man | `n1` to `n3` | not kept |

"Not kept" means that the id is not in the film's files. New lines are recorded [with Kokoro](../../VOICES.md#record-a-new-line).

## Credits

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The end card of the draft has this line. Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | This city never sleeps | 4.0 | Night. Shrimp walks through the wet street. "This city never sleeps." |
| S02 | I found out why | 2.7 | Somewhere, a bongo. His feelers twitch. "I found out why." |
| S03 | Four hundred | 5.4 | His office. A tower of paper on the desk, taller than he is. "Four hundred noise complaints. Nobody was doing anything about it." |
| S04 | So I did | 2.6 | The top one. NOISE COMPLAINT. WHO: guy with bongos. HOW LOUD: medium. WHAT SHOULD WE DO? Send a polite letter. The revolver lies on it. "So I did." |
| S05 | The bongos | 3.2 | A man plays the bongos. It is quite nice. Shrimp stops next to him. |
| S06 | A noise complaint | 2.0 | "There's been a noise complaint." |
| S07 | Is it the bongos? | 3.9 | He stops at once. "Oh! Sorry, man. Is it the bongos?" |
| S08 | It was the bongos | 3.9 | BANG. Spaghetti. "It was the bongos." |
| S09 | The chips | 2.6 | A woman eats chips. Crunch. Crunch. |
| S10 | What noise? | 3.4 | Off screen: "Noise complaint." "What noise?" She does not stop chewing. Crunch. |
| S11 | That noise | 2.5 | BANG. The bag of chips lands on the spaghetti. Crunch. |
| S12 | The library | 3.4 | A library. Total silence. "I'm here about a noise complaint." |
| S13 | Shhh | 1.9 | She raises one finger. "Shhh!" |
| S14 | Loudest shush | 3.9 | BANG. A plate of spaghetti behind the counter. Her glasses land on top. "Loudest shush I ever heard." |
| S15 | The mime | 3.7 | A mime works on his wall. He makes no sound of any kind. "I've had eleven complaints about you." |
| S16 | Who, me? | 2.0 | The mime points at himself. Who, me? |
| S17 | Do not raise your voice | 2.7 | "Don't you raise your voice at me." |
| S18 | Silence | 2.6 | BANG. A quiet plate of spaghetti in a beret. |
| S19 | Always more in the pocket | 4.8 | He loads six bullets, one by one. "Six shots. Then I reload. There's always more in the pocket." The cylinder snaps shut. |
| S20 | Out of complaints | 6.0 | The desk is empty. "By midnight, I was out of complaints." He looks up, slowly. "So I went by looks." |
| S21 | You look loud | 2.0 | "You look loud." |
| S22 | I have not said anything | 4.3 | "I... I haven't said anything." BANG. |
| S23 | Loud shirt | 2.9 | A man in a Hawaiian shirt waves. "Loud shirt." BANG. |
| S24 | It is just bread | 2.6 | A man with a baguette. "It's... it's just bread." |
| S25 | Sounds crusty | 3.0 | "Sounds crusty." BANG. The bread survives. |
| S26 | The elbows of a drummer | 3.8 | A man waits for a bus. "He had the elbows of a drummer." BANG. |
| S27 | Did they do it? | 3.5 | He walks past all of them. "Did they do it? They looked like they could." |
| S28 | Enough in my book | 2.6 | His book. It is a book. DID THEY DO IT? THEY COULD HAVE = ENOUGH. "That's enough in my book." |
| S29 | One cricket | 3.0 | Nobody left. Then: a cricket. He turns his head very slowly. |
| S30 | Cricket | 2.7 | Chirp. Chirp. BANG. Very small spaghetti. |
| S31 | Finally. Quiet. | 4.4 | A long breath out. "Finally. Quiet." He closes his eyes. Then every window on the street begins to shake. |
| S32 | The noisy man | 4.4 | A man playing EVERYTHING. Drums, a gong, six speakers, eight megaphones, alarm clocks, fireworks, a chainsaw. "WOOOO! YEAH! LOUDER!" Two cops cover their ears. |
| S33 | Everything at once | 2.2 | Sticks, hair, sparks. He is having the best night of his life. |
| S34 | Needs to be stopped | 4.4 | "Oh my God! This guy needs to be stopped!" "WHAT?!" |
| S35 | Way too noisy | 3.6 | "He's WAY too noisy!" "WHAT?!" |
| S36 | Thank God | 3.0 | Shrimp walks in from the dark. "Detective Shrimp! Thank God!" |
| S37 | Sir! | 2.9 | He has to shout. "SIR! There's been a noise complaint!" |
| S38 | From who? | 3.0 | Everything stops. One cymbal goes round and round. He is very polite about it. "From who?" |
| S39 | Everyone | 1.9 | "Everyone." |
| S40 | Louder | 3.3 | He thinks about this. He nods. Then he does it LOUDER. "WAAAAAH!" |
| S41 | Click | 3.4 | He aims. Click. He looks at the gun. Click click click click. |
| S42 | Like I always do | 4.6 | "That's okay. I'll reload. Like I always do." His hand goes into his pocket. |
| S43 | The pocket | 2.8 | His open hand: some lint, one button, a single noodle. |
| S44 | No more bullets | 2.6 | "No more bullets." |
| S45 | Out of bullets! | 2.5 | The cops: "He's out of BULLETS!" |
| S46 | What now? | 3.6 | Behind the noise he turns to us, slowly. "What... now?" |
| S47 | Dun | 0.95 | DUN! The noisy man hits everything. |
| S48 | Dun! | 0.95 | DUN! The cops. |
| S49 | DUUUN! | 2.4 | DUUUN! Shrimp. The noise blows his hat off. |
| S50 | Noise Complaint | 5.0 | The title, written in spaghetti on a checked tablecloth. |
