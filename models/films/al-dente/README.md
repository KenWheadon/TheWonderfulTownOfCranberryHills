# Al Dente

Shrimp Detective, part 1. He solves every crime by turning the suspect into spaghetti.

Episode 26 in the [wiki](../../../wiki/README.md): [Shrimp Detective](https://www.youtube.com/watch?v=TMVnT7d_vXM&list=PLNmQumVO6xuE)

## Set it up

```
python models/tools/setup_film.py al-dente
cd workspace/al-dente/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Voice recordings: [`vo/`](vo/), one file per line
- Word timings for lip sync: [`words.json`](film/words.json)
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clips (CMU): 16_15, 37_01, 77_02, 88_06
- Poly Haven assets it can load: kloofendal_48d_partly_cloudy_puresky, wide_street_01, GreenChair_01, desk_lamp_arm_01, drawer_cabinet, fern_02, fire_hydrant, jacaranda_tree, metal_office_desk, metal_trash_can, office_notepads, ornate_mirror_01, planter_box_01, shrub_03, street_lamp_01, trashbag, tree_small_02, utility_box_01, vintage_cabinet_01, wall_clock, water_manhole_cover, wooden_bookshelf_worn, brushed_concrete, clean_asphalt, concrete_pavement, concrete_pavement_02, red_brick, wood_floor, worn_asphalt

## Voices

| Character | ElevenLabs voice id |
|---|---|
| Cheeto Clown | `1riC9LCgsmhq4ZULTvAz` |
| Moray Eel / Chief Eel | `aWSwMfJOK8iYZivczje6` |
| Shrimp Detective | `cymHWdiF8WjUCg6vvFxx` |
| The client with the pearls | `kfvIMuzo1IW4QLnsCT92` |

## Shots

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | This city never sleeps | 5.4 | Night, rain, one good lamp. "This city never sleeps. I checked. That's a crime." |
| S02 | The name is Shrimp | 3.3 | "The name's Shrimp. I'm a detective." |
| S03 | Suspicious hydrant | 3.9 | He finds a fire hydrant. "A hydrant. Just... standing there." |
| S04 | First arrest | 2.7 | Bang. The hydrant is now spaghetti. |
| S05 | Case closed | 2.7 | He blows the smoke off his revolver. "Case closed." |
| S06 | Good evening | 2.3 | The Cheeto Clown stops to say hello. "Evening, detective!" |
| S07 | That's what they all say | 3.0 | Shrimp has heard this one before. "Evening? That's what they all say." |
| S08 | Second arrest | 2.9 | Bang. The clown is spaghetti. His Cheetos land on top. |
| S09 | Two for two | 1.9 | "Two for two." |
| S10 | Then she walked in | 5.2 | His office. The door opens. "Then she walked in. And walking in... is how it starts." |
| S11 | The case | 4.9 | "Detective. Somebody stole my pearls." |
| S12 | One question | 2.0 | "You're wearing pearls." |
| S13 | Other pearls | 2.5 | "These are my other pearls." |
| S14 | Other... | 2.6 | His eyes narrow. The revolver comes up by itself. "Other... pearls." |
| S15 | Third arrest | 2.9 | Bang. The client is spaghetti. The pearls land on top. |
| S16 | Loud | 2.5 | The phone rings. "Loud." Bang. |
| S17 | Bright | 1.9 | His own desk lamp. "Bright." Bang. |
| S18 | Fern | 2.0 | "Fern." Bang. |
| S19 | It is for him | 5.0 | The spaghetti rings. He picks up a noodle. "Talk." The chief: "My office. Now." |
| S20 | The chief | 5.7 | Chief Eel has read the report. "Shrimp. Tonight you shot a hydrant, a clown, and the client." |
| S21 | All solved | 1.8 | "All solved." |
| S22 | Best month ever | 3.2 | The chief can't argue with that. "That is... our best month ever." |
| S23 | The badge | 2.2 | "But I have to take your badge." |
| S24 | Take | 2.6 | He thinks about the word. "Take? That's theft." |
| S25 | Fourth arrest | 2.9 | Bang. The chief is spaghetti. The badge lands on top. |
| S26 | The last suspect | 6.1 | He sees a stranger on the wall. "Then I saw him. Hat. Coat. Gun. Shrimp." |
| S27 | Standoff | 2.8 | "Drop it." The mirror: "You drop it." |
| S28 | Fifth arrest | 2.5 | Bang. |
| S29 | Respect | 1.9 | "He was fast." |
| S30 | Evidence | 3.8 | He eats the evidence. "Needs garlic." |
| S31 | You | 5.0 | He looks at us. "And you. You've been watching the whole time." He takes aim. Bang. |
| S32 | The end | 6.0 | The title, written in spaghetti on a checked tablecloth. |
