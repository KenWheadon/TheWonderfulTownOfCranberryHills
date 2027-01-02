# Dry Clean Only

Pig Man goes to Tracksuit Suits for one tracksuit. Dry Eye Eel will not sell him one. The sign on the wall says DRY CLEAN ONLY, and it means the customers.

The storyboard is approved and this is the finished film, waiting for Ken to approve it. Watch it here: [dry-clean-only.mp4](dry-clean-only.mp4), 1:14, 1280x720. It is not published yet.

It is the short about the shop from the [Tracksuit Suits commercial](../tracksuit-suits/). "Dry clean only." was the eel's one line there. Here he means it.

## Set it up

It needs two workspaces: see [`film/README.md`](film/README.md).

- Code: [`film/`](film/), shot list in [`shots_dco.py`](film/shots_dco.py)
- Script: [SCRIPT.md](SCRIPT.md)
- Storyboard: [storyboard.jpg](storyboard.jpg), with the pictures and times of the finished film
- Voice recordings: [`vo/`](vo/), one file per line, and their word timings: [`words.json`](film/words.json)
- The customers, the sign, the dry cleaner's rail and the props: [`dco.py`](film/dco.py)
- A tracksuit for people of the folk kind: [`tracksuit.py`](film/tracksuit.py)
- All the music and every sound, made in code: [`score_dco.py`](film/score_dco.py), mixed by [`mix3.py`](film/mix3.py)
- Motion capture clips (CMU): 07_01, 37_01, 77_02

The mix uses no sound files. Its levels are checked and two speech recognisers listened to every line in it, but nobody had listened to it by ear when it was put here.

## Lore

- Tracksuit Suits is dry clean only. So are its customers. The sign says so: DRY CLEAN ONLY, and under it, THIS MEANS YOU.
- Dry Eye Eel sells by inspection. Dry and clean are two different things, and he says which one you are not.
- There is a dry cleaner's next door, through two flaps in the wall. It does people. They come back on the ceiling rail, on a hanger, in plastic, pressed flat.
- A tracksuit is $19. So is somebody in one.
- Pig Man now owns a tracksuit, and himself.
- Cheeto Clown comes out of the dry cleaner's as orange as he went in.

The shop, its owners and the idea of customers trying to buy something there are the creator's. The story and the words are drafts by Claude.

## Voices

All free Kokoro voices, so all 24 lines can be made again at no cost with [`vo_dco.py`](film/vo_dco.py).

| Line | Who | Words |
|---|---|---|
| `p1` | Pig Man | One tracksuit, please. |
| `c1` | Tracksuit Crab | We LOVE tracksuits! |
| `e1` | Dry Eye Eel | Dry clean only. |
| `p2` | Pig Man | Fine. I won't wash it. |
| `e2` | Dry Eye Eel | Not it. You. |
| `e3` | Dry Eye Eel | Dry. |
| `e4` | Dry Eye Eel | Not clean. |
| `e5` | Dry Eye Eel | Clean. |
| `e6` | Dry Eye Eel | Not dry. |
| `e7` | Dry Eye Eel | Dry. Clean. |
| `p3` | Pig Man | He's covered in cheese! |
| `e8` | Dry Eye Eel | Where? |
| `p4` | Pig Man | How do I get clean, without getting wet? |
| `c2` | Tracksuit Crab | Dry cleaners! Next door! |
| `p5` | Pig Man | One tracksuit, please. |
| `e9` | Dry Eye Eel | Dry. Clean. |
| `c3` | Tracksuit Crab | NOW you need a tracksuit! |
| `p6` | Pig Man | I'm a customer. |
| `e10` | Dry Eye Eel | You're on a hanger. |
| `g1` | Granny | Ooh. This one's warm. |
| `g2` | Granny | How much? |
| `e11` | Dry Eye Eel | Nineteen dollars. |
| `p7` | Pig Man | I'll take me. |
| `c4` | Tracksuit Crab | Sold! |

The crab and the eel are `bm_lewis`, 2.5 and 1.3 semitones down, as in their own films. Pig Man (`am_eric+am_liam`, up 1) and Granny (`am_echo+am_santa`, up 2) are stand-ins for their ElevenLabs voices. Cheeto Clown only crunches.

## Credits

On the end card: Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.

The title is set in Luckiest Guy (Apache 2.0, [licence](../../licenses/font-luckiestguy-Apache-2.0.txt)). Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

29 shots.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | One customer | 2.7 | Pig Man walks in, in muddy boots. Granny is feeling a sleeve. Cheeto Clown is trying on a white tracksuit. Sound: a shop bell. Boots. |
| S02 | One tracksuit | 1.9 | He knows exactly what he wants. Pig Man: One tracksuit, please. |
| S03 | We love tracksuits | 2.0 | The Tracksuit Crab throws up a claw with one blue tracksuit in it. Tracksuit Crab: We LOVE tracksuits! |
| S04 | Dry clean only | 3.0 | Pig Man reaches for the tracksuit. Dry Eye Eel puts his head in between, on all of his neck. Dry Eye Eel: Dry clean only. |
| S05 | I won't wash it | 1.9 | He has thought of everything. Pig Man: Fine. I won't wash it. |
| S06 | You | 2.3 | He does not blink. Dry Eye Eel: Not it. You. |
| S07 | The sign | 1.6 | It has been on the wall the whole time. Sound: one small bell. |
| S08 | Dry | 1.9 | Border control. His head goes over Pig Man from the collar down. Dry Eye Eel: Dry. |
| S09 | Not clean | 2.0 | Boots. Mud. A long look. Dry Eye Eel: Not clean. |
| S10 | The other customer | 3.0 | Pig Man marches out. Cheeto Clown eats one Cheeto, wipes his hand on the white tracksuit, and the white tracksuit starts to go orange. Sound: crunch. Outside, a car wash starts. |
| S11 | Not dry | 3.5 | Pig Man is back, in a shower cap, spotless, and dripping. One drop leaves his nose. Dry Eye Eel watches it all the way down. Dry Eye Eel: Clean. Sound: plink. Dry Eye Eel: Not dry. |
| S12 | Dry. Clean. | 2.7 | Cheeto Clown comes up to pay. The white tracksuit is orange from top to bottom, and so is everything else. Dry Eye Eel looks him over. Dry Eye Eel: Dry. Clean. |
| S13 | Covered in cheese | 1.7 | Water runs off his shower cap. Pig Man: He's covered in cheese! |
| S14 | Where? | 2.1 | Dry Eye Eel looks for the cheese. All he can see is orange. Crunch. Dry Eye Eel: Where? Sound: crunch. |
| S15 | A fair question | 2.6 | He works it out, and it does not work out. Pig Man: How do I get clean without getting wet? |
| S16 | Next door | 2.3 | He is thrilled. He points at the two flaps in the wall. Tracksuit Crab: Dry cleaner's! Next door! |
| S17 | Dry cleaning | 2.5 | Steam comes out round the edges. Something heavy comes down, twice. Cheeto Clown strolls out with his tracksuit. Sound: hiss. Thump. Thump. |
| S18 | Delivery | 3.5 | Pig Man comes back into the shop along the ceiling rail, on a hanger, in a plastic bag, pressed flat. He squeaks to a stop. Sound: squeak, squeak, squeak. Clunk. |
| S19 | Again | 2.0 | Nothing about him has changed. The plastic goes in and out when he talks. Pig Man: One tracksuit, please. |
| S20 | Dry and clean | 2.8 | Border control again. He goes round the bag once. He is, for him, delighted. Dry Eye Eel: Dry. Clean. |
| S21 | Now you need one | 2.5 | The Crab points at us. Then he takes the zip and does us up. Tracksuit Crab: NOW you need a tracksuit! Sound: zzzip. |
| S22 | You're on a hanger | 3.6 | Pig Man has his tracksuit. He is wearing it, on his hanger, on the rail, between a red one and a green one. Pig Man: I'm a customer. Dry Eye Eel: You're on a hanger. |
| S23 | Nineteen dollars | 1.7 | A claw snaps a price tag on him. Sound: click. |
| S24 | This one's warm | 3.5 | Granny works her way along the sleeves. Green. Red. The next sleeve has an arm in it. Granny: Ooh. This one's warm. |
| S25 | How much? | 3.3 | They talk across him. Her purse opens. Granny: How much? Dry Eye Eel: Nineteen dollars. Sound: a purse clicks open. |
| S26 | I'll take me | 2.9 | He looks at the purse. He looks at the tag. A hand comes up out of the sleeve with a twenty in it. Pig Man: I'll take me. |
| S27 | Sold | 1.3 | The happiest crab in the world. Tracksuit Crab: SOLD! |
| S28 | One tracksuit, one customer | 4.2 | Pig Man walks out of the shop in his new tracksuit. He is carrying himself, by the hook. Sound: boots that do not squelch. The bell. |
| S29 | The end | 2.6 | Dry Clean Only. Starring Pig Man. Sound: one last bell. |
