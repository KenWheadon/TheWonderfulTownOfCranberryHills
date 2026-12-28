# Duty Free

The Yakuza Frogs smuggle things that are perfectly legal, and keep getting caught.

Episode 30 in the [wiki](../../../wiki/README.md): [Duty free](https://www.youtube.com/watch?v=hkYiVkcDssI&list=PLNmQumVO6xuE)

## Set it up

```
python models/tools/setup_film.py duty-free
cd workspace/duty-free/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py)
- Storyboard: [storyboard-1.jpg](storyboard-1.jpg), [storyboard-2.jpg](storyboard-2.jpg)
- Voice recordings: [`vo/`](vo/), one file per line
- Word timings for lip sync: [`words.json`](film/words.json)
- Notes from the build: [`film/README.md`](film/README.md)
- Motion capture clips (CMU): 17_08, 77_02, 88_06
- Poly Haven assets it can load: kloofendal_48d_partly_cloudy_puresky, wide_street_01, bananas, concrete_road_barrier, covered_car, fire_hydrant, garden_gnome, metal_trash_can, painted_wooden_bench, planter_box_01, potted_plant_01, potted_plant_04, shrub_03, street_lamp_01, water_manhole_cover, wooden_cutting_board, wooden_stool_01, brushed_concrete, clay_plaster, clean_asphalt, concrete_pavement, concrete_pavement_02, dark_wooden_planks, hinoki_planks, japanese_cedar_planks, red_brick, worn_asphalt

## Voices

| Character | ElevenLabs voice id |
|---|---|
| Frog boss | `M5E055lOUxMi0kJpGyE9` |
| Frog dealer | `OTMqA7lryJHXgAnPIQYt` |
| Small frog | `EaX6rnyDKjJx35tchi80` |
| Nana | `0rEo3eAjssGDUCXHYENf` |
| Mall cop | `SDARFhQygpPvpLh7Ad1B` |
| Border officer | `LysucvtFmzi1NVAE0rKp` |
| City cop | `tmHt9OXLAa0z2IPF4k0Y` |
| Security guard | `7Nn6g4wKiuh6PdenI9wx` |

## Shots

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | A business meeting | 4.8 | The hideout, before dawn. The boss, very grave: "Gentlemen. Today... we smuggle." |
| S02 | The goods | 2.9 | He opens a steel briefcase. It is lined with foam. "Bread." |
| S03 | A question | 3.4 | The small one, carefully: "Boss? Is bread illegal?" |
| S04 | Never suspect us | 4.5 | "No. That is why they will never suspect us." |
| S05 | The border | 3.6 | They walk up to the checkpoint with the briefcase. Behind them the other two have set up a card table. |
| S06 | Anything to declare? | 2.3 | A tired border officer. "Anything to declare?" |
| S07 | No | 2.7 | The boss: "No." The small one starts to swell. Behind them, the deck and the sword come out. |
| S08 | It is bread | 3.4 | "It's bread! It's bread, it's all bread!" Behind him, a tongue leaves with a man's wallet. |
| S09 | Just bread | 3.2 | The officer looks into the briefcase for some time. "This is... just bread." |
| S10 | We will go quietly | 2.6 | "We will go quietly." Both hold out their wrists. |
| S11 | Bread is legal | 2.4 | "Bread's legal. Go ahead." |
| S12 | To prison? | 1.9 | A long pause. "To prison?" |
| S13 | To the city | 1.5 | "To the city." |
| S14 | Very polite | 2.9 | They bow. Store price 3 dollars, smuggled price 900. The victim checks every pocket. |
| S15 | The street | 3.0 | Two frogs stand very casually outside a fruit shop. Bananas: 25 cents. A police officer is looking at them. |
| S16 | Is that a banana? | 2.3 | "Sir? Is that a banana?" |
| S17 | On the phone | 2.5 | He is holding it to his ear. "I am on the phone." The sword comes down behind him. |
| S18 | Fourteen more | 2.6 | "You got fourteen more in your jacket." |
| S19 | Also phones | 2.8 | The small one, stuffed with bananas: "Those are also phones." Another wallet goes. |
| S20 | Bananas are legal | 2.5 | "Baby, bananas are legal." |
| S21 | For your silence | 2.9 | He offers a fat envelope. "Please. For your silence." |
| S22 | You do not have to pay me | 2.9 | "Sir, you do not have to pay me." |
| S23 | It is in the budget | 2.9 | "It is in the budget." Fruit shop price $3.75, smuggled price $2,400. |
| S24 | The guard | 2.7 | Two frogs and a floor lamp in a hat and tie. "Is that a lamp?" |
| S25 | Our cousin | 2.7 | "This is our cousin." The lamp switches itself on. |
| S26 | Okay | 2.6 | The guard thinks about it. "Okay." Lamp shop price 12 dollars, smuggled price 1,800. |
| S27 | Halt! | 3.5 | A pram. A mall cop rolls in on his scooter. "Halt! What's in the stroller?" |
| S28 | A baby | 1.9 | A pause. "A baby." |
| S29 | The baby | 1.9 | It is a garden gnome, tucked in. |
| S30 | That is a garden gnome | 2.8 | "That is a garden gnome." |
| S31 | Big for his age | 2.5 | "He's big for his age." A tongue crosses the food court. |
| S32 | Right there | 2.7 | "We sell those right there. Four dollars." |
| S33 | Garden World | 1.7 | A wall of identical gnomes. 4 dollars. |
| S34 | Six hundred | 3.4 | He looks at the shop for a long time. "We paid six hundred." |
| S35 | Ouch | 2.4 | "Ouch." |
| S36 | Grandma | 3.2 | A very small grandma is standing in their way. "What's in the box?" |
| S37 | Nothing | 2.2 | The box says DO NOT OPEN. "Nothing, ma'am." |
| S38 | Open it | 1.6 | "Open it." |
| S39 | That is milk | 2.7 | The lid opens. One carton of milk. "That's milk." |
| S40 | Yes ma'am | 1.9 | "Yes, ma'am." In the background, the same man falls for it again. |
| S41 | It is warm | 2.1 | She holds the carton. "It's warm." |
| S42 | The apology | 4.3 | "We are very ashamed, ma'am." They bow. A tongue flies over them towards her purse. She catches it. |
| S43 | Young man | 2.2 | She does not even look at it. "Young man." |
| S44 | Thorry | 2.5 | The dealer, at the other end of it: "Thorry, ma'am." |
| S45 | She lets go | 1.9 | Snap. Corner store price 3 dollars, smuggled price 3,300. |
| S46 | The books | 3.6 | Home. Bread, bananas, a gnome and warm milk on the table. "Today, we made two dollars." |
| S47 | Nine thousand | 3.4 | "And we spent... nine thousand." |
| S48 | What about these? | 2.6 | The dealer raises a hand. "Boss? What about these?" |
| S49 | These | 3.6 | He opens his mouth. Every wallet in the city falls out. |
| S50 | Silence | 2.6 | Nobody says anything. The small one blinks. Left. Then right. |
| S51 | That is illegal | 3.3 | The boss is appalled. "Put those away. That is illegal." |
| S52 | Ribbit | 1.8 | The big one agrees. "Ribbit." |
| S53 | Lost property | 4.4 | The border officer, the cop, the guard and the mall cop, all patting their pockets. "Anybody seen my wallet?" |
