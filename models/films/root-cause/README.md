# Root Cause

Shrimp Detective is out of bullets, and the noisy man is still playing. There is only one place to get more: the bullet tree. He finds it dry, and digs down to the roots to see who is drinking it.

It is part 2 of the noise complaint story and starts where [Noise Complaint](../noise-complaint/) stops. It is [episode 55 on YouTube](https://www.youtube.com/watch?v=LQr4No15u6Y&list=PLNmQumVO6xuE). The file is here too: [root-cause.mp4](root-cause.mp4), 3:17, 768x432.

## Set it up

```
python models/tools/setup_film.py root-cause
cd workspace/root-cause/film
python film.py board --shot S01
```

- Code: [`film/`](film/), shot list in [`shots.py`](film/shots.py)
- Storyboard: [storyboard.jpg](storyboard.jpg)
- Every line and voice setting: [`lines.py`](film/lines.py). Voice recordings: [`vo/`](vo/), one file per line
- Word timings for lip sync: [`words.json`](film/words.json)
- Manga: [chapter 8](../../manga/root-cause-chapter-8.pdf), 42 pages
- Notes from the build: [`film/README.md`](film/README.md)
- The bullet tree and its face, the hill, the woods, the tunnel, the cave and digging: [`roots.py`](film/roots.py)
- The burglars, the tree's tears and the burning city: [`hunt.py`](film/hunt.py)
- Motion capture clips (CMU): 16_15, 37_01, 77_02, 88_06
- Poly Haven assets: the same as [Noise Complaint](../noise-complaint/README.md), and `setup_film.py` gets them
- No recorded sound effects: [`sound.py`](film/sound.py) and [`mix.py`](film/mix.py) make every sound and all the music

## Voices

All recorded [with Kokoro](../../VOICES.md#record-a-new-line) by [`voices.py`](film/voices.py). Lift raises only the pitch, and song makes the melody of the sentence wider.

| Character | Lines | Kokoro voice | Speed | Pitch | Lift | Song |
|---|---|---|---|---|---|---|
| Shrimp Detective | `s1`, `s2`, `s3`, `s4`, `v1`, `s5`, `s6`, `s7`, `v2`, `v3`, `s8`, `s9`, `s10`, `v4`, `s11`, `s12`, `s13`, `s14`, `v5`, `s15`, `s16`, `s17`, `s18`, `s19`, `s20`, `s21`, `s22`, `s23`, `s24`, `s25` | `am_michael` | 0.9 | -1 | 0 | 1 |
| First officer | `k1`, `k2`, `k3`, `k4` | `am_eric` | 1.12 | 1 | 3 | 1.25 |
| Second officer | `j1`, `j2` | `af_sky+bf_lily` | 1.05 | 0 | 2.5 | 1.25 |
| The noisy man | `n1` | `am_puck+am_fenrir` | 0.85 | 1 | 4.5 | 1.3 |
| The bullet tree | `t1`, `t2`, `t3`, `t4`, `t5`, `t6`, `t7`, `t8`, `t9`, `t10`, `t11`, `t12`, `t13`, `t14`, `t15` | `bf_isabella+bf_emma` | 0.92 | -3 | 0 | 1.2 |
| Burglar | `g1`, `g2`, `g3` | `am_puck` | 1.05 | 1.5 | 0 | 1.15 |

Shrimp Detective has the tone from [`voices-kokoro.json`](../../voices-kokoro.json) on top. He sounds different in Noise Complaint, which has the older recordings.

## Credits

Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. The last shot has this line. Everything else is in [CREDITS.md](../../CREDITS.md).

## Shots

52 shots.

| Shot | Name | Seconds | What happens |
|---|---|---|---|
| S01 | Still going | 2.4 | The noisy man, exactly as loud as we left him. "WOOOO! LOUDER!" |
| S02 | What do we do? | 3.3 | "He's out of bullets! What do we do?" "WHAT?!" |
| S03 | One place | 4.6 | He watches the noise for a while. "There's only one place to get more." He turns to us. "The bullet tree." |
| S04 | A fairy tale | 4.5 | "The bullet tree? That's a fairy tale!" "Who's got a hairy tail?" |
| S05 | It is not hairy | 2.7 | He turns round and has a look. "It's not hairy." |
| S06 | Hold him off | 2.6 | He gives them everything he has. One noodle. "Hold him off till I'm back." |
| S07 | Freeze! | 3.9 | "With what?" He aims the noodle at the noisy man. "Freeze!" The noodle does not have it in it. |
| S08 | Without shooting anybody | 4.1 | He leaves. People he would normally have shot. "I'd never walked this street without shooting somebody." |
| S09 | Freeze | 3.0 | A burglar tiptoes past with a sack. The sack says NOT MINE. "Freeze." |
| S10 | Bang | 1.7 | He looks down the barrel. He has thought about this. "Bang." |
| S11 | Did you say bang? | 4.4 | The burglar has his eyes shut. He opens one. He pats himself. "Did you just... say bang?" |
| S12 | Give it a minute | 1.9 | "Give it a minute." |
| S13 | A minute | 4.9 | They give it a minute. A cricket. "I'm... gonna go." He goes. |
| S14 | He is out! | 2.4 | Round the corner. He cups his hand. "Hey, fellas! He's OUT!" |
| S15 | One night | 4.1 | He walks out of town. Behind him, one burglar. Then all of them. "The city could live without me for one night." |
| S16 | You ask questions | 5.7 | The woods. Mist and crickets. "Nobody finds the bullet tree. You find trees. And you ask questions." |
| S17 | Are you a bullet tree? | 3.2 | He questions a tree at gunpoint. "You a bullet tree?" The tree says nothing. |
| S18 | How about you? | 2.0 | Another tree. "How about you?" |
| S19 | And you, kid? | 2.5 | A very small tree. He bends down. He puts the gun away first. "And you, kid?" |
| S20 | Nobody talked | 3.6 | His book. Tree 1: silent. Tree 2: silent. Tree 3: shady. Tree 4: just a kid. NOBODY TALKED. "Four hundred trees. Nobody talked." |
| S21 | One of them cracked | 4.2 | A voice behind him: "Over here, you idiot." He does not turn round straight away. "One of them cracked." |
| S22 | Look who needs something | 4.9 | The mist opens. A hill, a moon, and a tree hung with bullets. It has a face. "Well, well. Look who needs something." |
| S23 | Not one letter | 3.7 | The tree is not pleased. "Ten years. Not one letter." |
| S24 | Not a letter guy | 2.2 | "I'm not a letter guy." |
| S25 | Look at me | 4.6 | Her bullets are brown and wrinkled, like raisins. One lets go. "I used to be dripping with ammunition. Now look at me." |
| S26 | Pfft | 3.4 | He loads one anyway and fires at the sky. Pfft. It leaves the barrel slowly and falls on the ground. |
| S27 | Who did this to you? | 2.0 | He gets serious. "Who did this to you?" |
| S28 | I cannot bend down | 5.0 | "How should I know? It's in my roots. I can't bend down." She has a point. |
| S29 | Wipe your feet! | 4.2 | He is already digging. "I'll get to the bottom of this." "Wipe your feet!" |
| S30 | Past lunch | 5.1 | The hill, cut open. The roots are very straight and very yellow. "I dug past the dirt. Past the rocks. Past lunch." |
| S31 | You hear that? | 6.0 | The bottom of the hole. Thump. Thump. Dirt falls on his hat. "You hear that?" Her voice comes down the roots: "I've heard nothing else ALL NIGHT!" |
| S32 | A potted plant | 5.8 | A cavern. All of her roots end in one enormous flower pot, and the pot is shaking. "You're a potted plant." A pause. "We don't talk about it." |
| S33 | It was full of water | 5.0 | At every thump the last of the water jumps out of the pot. "It was full of water. Then the noise started." |
| S34 | Never | 2.6 | The care label. LIGHT: A LITTLE. WATER: A LOT. NOISE: NEVER. |
| S35 | Him | 1.1 | A flash of the noisy man, having the best night of his life. |
| S36 | The root cause | 9.0 | He works it out, slowly. "The noise shakes the pot. The pot goes dry. The tree goes dry." The horns wait. "It was a noise complaint the whole time." |
| S37 | One drop would do | 6.6 | A problem. "I can't stop him without bullets." "I can't grow bullets without water. One drop would do." |
| S38 | I am a detective | 4.2 | "Have you tried crying?" He takes this badly. "I'm a detective." |
| S39 | Something sad | 3.2 | He looks into the empty pot. "Think of something sad." Thump. Thump. |
| S40 | That mime | 7.7 | A long time passes. "That mime." His feelers droop. "He never said goodbye." One tear. |
| S41 | One drop | 2.6 | It lands on a dry root. Plink. Something lights up. |
| S42 | Ping | 3.0 | Up on the hill, one bullet out of nine fills out and shines. Ping. |
| S43 | Make it count | 5.8 | He holds out a hand. One bullet falls into it. "One. That's all I've got. So make it count." |
| S44 | One | 2.9 | He holds it up. He counts it. "One." |
| S45 | Close enough | 2.7 | The tree looks at him for some time. "Close enough." |
| S46 | Loaded | 2.2 | One bullet goes in. The cylinder snaps shut. |
| S47 | There has been a complaint | 5.0 | He walks. "Where are you going?" He stops, he does not turn round. "There's been a noise complaint." |
| S48 | One night | 4.8 | Over the top of the hill: the city. It is on fire. Most of it. "I was gone... one night." |
| S49 | Dun! | 1.0 | DUN! Something large blows up. |
| S50 | Dun dun! | 1.0 | DUN! His eyes. |
| S51 | Dun dun duuun! | 2.6 | DUUUN! The blast arrives. It takes his hat. |
| S52 | The end card | 5.0 | The title, written in spaghetti on a checked tablecloth. |
