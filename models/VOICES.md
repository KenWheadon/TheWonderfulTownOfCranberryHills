# Voices

**Which engine.**

- **Background, minor and new characters:** [Kokoro](https://github.com/thewh1teagle/kokoro-onnx). It is free and runs on your own computer, without an account or a key.
- **Characters who already have an ElevenLabs voice** (the table [below](#voices-made-with-elevenlabs), `voices.json` for programs): first check whether ElevenLabs is connected and has enough credits left for the lines. If it does, record them with their ElevenLabs voice. If not, use their Kokoro voice from `voices-kokoro.json`, and tell the person you work for that ElevenLabs was not available.

```
venv/bin/python models/tools/record_line.py --elevenlabs-check "Melikoi" "Every line this character says in the film."
venv/bin/python models/tools/record_line.py workspace/new-film v1 "Tree-ripened. So there's a tree." --character "Shrimp Detective" --elevenlabs
```

The check needs the key in `ELEVENLABS_API_KEY`, or an ElevenLabs connector that does the same. It exits 0 when that character can be recorded now. Never make an account, buy credits or ask anyone to. Use one engine per character within a film, and say in the film's README which lines are ElevenLabs.

**With the ElevenLabs connector** (an AI assistant that has `creative_generate_speech`), in place of the key:

1. `account_get_usage`: credits left are `character_limit` minus `character_count`. A line costs about 15 credits a word.
2. `creative_list_voices` with the character's voice name: use the id only if it matches the one in `voices.json`.
3. `creative_generate_speech` with that `voice_id`, model `eleven_v4` and `generations_count` 1. One take per line, and never call it again to retry, because each call is charged. An audio tag at the start, such as `[wistful, remembering]`, sets the delivery and is not spoken.
4. Download the file as `vo/NAME.mp3`. The result gives a start and end for each word: leave out the tag's words and write the rest to `words.json` as one `[start, end, "words"]` per sentence.
5. Add the film to that character's `films` in `voices.json`, and say in the film's README which lines are ElevenLabs, with the prompt.

Fresh Pasta's `v1` was made this way.

## Record a new line

- **Avatar films:** put the line in the film's `voices.py`. See [the avatar film guide](AVATAR-FILMS.md#how-a-film-is-made).
- **All other films, Shrimp Detective too:** make a working folder with `setup_film.py`, then run this from the top of the repository. It writes the recording to `vo/` and the timing for lip sync to `words.json`.

```
venv/bin/pip install kokoro-onnx soundfile numpy pyworld
venv/bin/python models/tools/record_line.py workspace/new-film v1 "Tree-ripened. So there's a tree." --character "Shrimp Detective"
```

The first run downloads the voice model, about 350 MB, from GitHub. The name of the line (`v1`) is what `shots.py` and `mix.py` call it.

**Which voice.** `--character` looks the name up in [`voices-kokoro.json`](voices-kokoro.json), which has a voice for every character of the first 33 ElevenLabs films, also listed [below](#the-elevenlabs-cast-in-kokoro). The two officers and the noisy man of `noise-complaint` got theirs in `root-cause`; the other new people in it have none yet. To change a character's voice for good, change it there. For a new character, give `--voice`, `--speed`, `--pitch` and `--lift` yourself, then add the choice to the file. A Kokoro voice does not sound the same as the old recordings, so use one or the other for a character within a film, and say so if a film mixes the two.

**Short words and sounds.** Kokoro spells "Shhh" out as letters, and a single short word such as "One." can come out as another word.

- For "shh" and "psst", write `<shh>` or `<psst>` with [Market Price's `voices.py`](films/market-price/film/voices.py). It makes the sound from noise, coloured like the character's own voice.
- For a single short word, give the line a `carrier`: the voice says a whole sentence that ends in the word, and only the word is kept. See `s9` in [`lines.py`](films/market-price/film/lines.py).
- Play each new line, or run a speech recogniser over it, before you draw the shot.

If something stops you from recording, such as a blocked download, tell the person you work for at once, and what would fix it.

## A song

Kokoro speaks but does not sing. For [Farty Boys](films/farty-boys/), [`song.py`](films/farty-boys/film/song.py) records each syllable once and puts it on its note and its beat with WORLD (`pip install pyworld`). The song is one list, `U`: beat, length in beats, syllable, sounds, MIDI note. It also writes the times for the lips. The result is clear but sounds like a robot with autotune. What helped the words come through:

- Make an F louder and the syllable before it shorter. "Farty" was first heard as "varsity".
- Say the T in "farty" as a soft D, the way people sing it.
- Keep one voice well in front. A choir at the same level turns the words to mush.
- Check the finished mix with speech recognition, not only the voice on its own.

[The Shrimp Dance](films/shrimp-dance/) has a second way, with less singing: Shrimp Detective speaks his calls in his own voice, a crowd of Kokoro voices shouts them back in time, and only the chorus is sung. `song.py KOKORO c` makes one singer, so several can run at once, and `songcheck.py` has two speech recognisers listen. "Shrimp" was first heard as "trim". A louder "sh", and a band that steps back for that moment, fixed it.

[Say It Out Loud](films/say-it-out-loud/) and [Please Hold](films/please-hold/) have a third way, and it is the clearest. [`singer.py`](films/say-it-out-loud/film/singer.py) lets Kokoro say the whole phrase in one breath, finds each syllable in it, stretches the vowels to the beat and bends the pitch to the tune. The words stay words, for a goat with a ballad and for four policemen in harmony. `hearmix.py` has two speech recognisers listen to the finished sound.

## Voices made with ElevenLabs

Made with [ElevenLabs](https://elevenlabs.io), model `eleven_v4`, with voices from its voice library. The table gives the voice id for each character. New lines for these characters use these voices when ElevenLabs is connected with credits left, and their Kokoro voice otherwise; see [which engine](#voices). `voices.json` is the same table for programs.

The finished recordings are in each film under `vo/`. Tone is steered by tags in the text, such as `[deadpan]` or `[whispering]`, and by the punctuation.

| Character | Voice | Voice id | Delivery | Films |
|---|---|---|---|---|
| Cheeto Clown | Alan Ace | `1riC9LCgsmhq4ZULTvAz` |  | rug-pull, rug-pull-2, rug-pull-3, tandem, rug-court, rugnarok, ghost-toasters, the-bowl, no-standing, al-dente, well-well-well, angel-hair |
| Manhole Man | Jacob L. - Gritty Mobster | `HL5gV63zyFQqj0CXhajI` |  | rug-pull, rug-pull-2, rug-pull-3, ghost-toasters, the-bowl |
| Denise's bottom duck | Jacob L. - Gritty Mobster | `HL5gV63zyFQqj0CXhajI` |  | duck-machine |
| The duck on the tandem | Jacob L. - Gritty Mobster | `HL5gV63zyFQqj0CXhajI` |  | lunch-run |
| Sushi Man | Taro - Calm Japanese Narrator | `ytNLoGZJqcxJdw5TwXea` | deadpan, few words | a-regular-day, rug-pull-2, rugnarok, ghost-toasters, the-bowl, hold-the-pastrami |
| Mailman | Carlos | `u3TCgVDXAlLxqcxccagG` |  | a-regular-day |
| Pig Man | Quibble | `8BzjalMgEzfm9kp80AYY` |  | tandem, rugnarok, ghost-toasters, the-bowl, no-standing, well-well-well, lunch-run |
| Granny |  | `vFLqXa8bgbofGarf6fZh` |  | tandem, loose-change, ghost-toasters |
| Gym guy | Knox | `cgLpYGyXZhkyalKZ0xeZ` | screaming with joy; whispers once | tandem, mess-him-up |
| The Gamer | Sheldon | `ujcXHLWtGPYXnqBoMBgg` |  | portable, the-bowl |
| The kicker | Gravel Midnight | `M5E055lOUxMi0kJpGyE9` |  | portable |
| Frog boss | Gravel Midnight | `M5E055lOUxMi0kJpGyE9` | very polite | the-cut, duty-free, mess-him-up |
| Frog dealer |  | `OTMqA7lryJHXgAnPIQYt` | bored | the-cut, duty-free |
| Small frog |  | `EaX6rnyDKjJx35tchi80` |  | duty-free |
| Big frog |  | `RsWhJadjwfxA0DsrtYJe` |  | the-cut |
| Nelson |  | `EaX6rnyDKjJx35tchi80` |  | loose-change |
| Dot |  | `EMYWJ6jws25NB7xJgDxG` |  | loose-change |
| Kaylee |  | `Mq1xODcoHXXzYXUO0ImV` |  | loose-change |
| Tourist |  | `n27L8GNoVt7SPUboEQb7` |  | the-cut |
| Taco Shoes Guy |  | `rHWSYoq8UlV0YIBKMryp` |  | shell-company, cant-stop-the-magic |
| Brenda the Teller |  | `lRGgBdmdfHYNiqPVpbiS` | flat | shell-company, no-standing |
| Moray Eel / Chief Eel | Monotone Mike | `aWSwMfJOK8iYZivczje6` | completely flat | shell-company, no-standing, al-dente, business-meh, angel-hair |
| Nana |  | `0rEo3eAjssGDUCXHYENf` |  | return-window, duty-free, on-my-break, short-stack, job-security |
| Haunted Blender |  | `KjuWmOt9t4c5YfNrJTvn` |  | return-window |
| Todd |  | `RIxlkEgVTlW2XuYWyYjL` |  | return-window, arms-length ("Next." only, the rest stand-in) |
| Gary | Odd Todd | `SDARFhQygpPvpLh7Ad1B` |  | duck-machine |
| Dennis the moth | Odd Todd | `SDARFhQygpPvpLh7Ad1B` |  | rug-court, no-standing, angel-hair |
| Mall cop | Odd Todd | `SDARFhQygpPvpLh7Ad1B` |  | duty-free, on-my-break |
| Denise | Zibby | `wIzYfKZE8c87XZD7bDLH` |  | duck-machine |
| Waiter |  | `xru6qZB94sJdkyqP12qN` | dry | duck-machine |
| Judge Berber |  | `MKlLqCItoCkvdhrxgtLv` |  | rug-court, no-standing |
| The Prosecutor |  | `si0svtk05vPEuvwAW93c` |  | rug-court, no-standing |
| Bailiff |  | `m2FyY53BxwLLDu7VNDFb` |  | rug-court, no-standing |
| Ghost Toaster |  | `KTAbPR4QFlhaTpde6md8` |  | ghost-toasters |
| Haunted fridge |  | `C6J5avpvCt5D3XfSKeaC` |  | ghost-toasters |
| Bowl announcer |  | `GajVvhZvi2sVN7lYuhtB` |  | the-bowl |
| FBI lead agent |  | `M9UAxraM2w5tCjpOaIB0` |  | the-bowl |
| FBI agent one |  | `MYiFAKeVwcvm4z9VsFAR` |  | the-bowl |
| Shrimp Detective | Vane | `cymHWdiF8WjUCg6vvFxx` | dry, tired, short sentences | al-dente, the-cut, finger-food, angel-hair, served-cold, second-opinion, noise-complaint, shrimp-dance, melikoi-also-a-detective, doreens-diner, sole-mates-shoes, gummy-bear-emporium, i-dont-know, bass-pike-and-roe, tracksuit-suits, now-with-ham |
| The client with the pearls | Duchess | `kfvIMuzo1IW4QLnsCT92` |  | al-dente, angel-hair |
| Eye Witness | Timmy - Anxious Nerd | `mrQhZWGbb2k9qWJb5qeA` | nervous | angel-hair, i-saw-that, how-do-i-look |
| Melikoi | Edward | `zYcjlYFOd3taleS0gkk3` | jealous | served-cold, melikoi-also-a-detective, sole-mates-shoes |
| Spaghetti Hands | Charlie | `V1ThYH2bR7pWHIpXpKPj` | dignified | finger-food, mess-him-up |
| Salandra |  | `JaagUurP1dmW3WscoJ79` |  | second-opinion |
| Hot dog vendor |  | `v54DUrx2qPTkyzeYbsyW` |  | second-opinion |
| Doctor |  | `L5zW3PqYZoWAeS4J1qMV` |  | second-opinion |
| Surgeon |  | `PzfaLH4z7mk2kjv7sqpV` |  | second-opinion |
| Psychiatrist |  | `nzeAacJi50IvxcyDnMXa` |  | second-opinion |
| Rocket scientist |  | `342hpGp7PKo7DsTTVSdr` |  | second-opinion |
| Border officer |  | `LysucvtFmzi1NVAE0rKp` |  | duty-free |
| City cop |  | `tmHt9OXLAa0z2IPF4k0Y` |  | duty-free, on-my-break |
| Security guard |  | `7Nn6g4wKiuh6PdenI9wx` |  | duty-free, on-my-break |
| The Snail | Pauly | `OBLxU3DhFiBOh33EeRvi` |  | on-my-break, nobody-in-my-house, business-is-good |
| The seagull | Pauly | `OBLxU3DhFiBOh33EeRvi` |  | nugget |
| The Zebra | Frankie Slim | `eWmswbut7I70CIuRsFwP` |  | nobody-in-my-house, off-the-table |
| Pancake Man | George, perpetually exasperated | `O9Nfm6ANLL7Jj3qDdBKR` | manic | short-stack, cut again for an-arm-and-a-leg |
| Office man | George, perpetually exasperated | `O9Nfm6ANLL7Jj3qDdBKR` |  | job-security |
| Businessman in the diner |  | `caEnMOdY2i3Qam4WK9D4` |  | short-stack, business-meh |
| Foodie |  | `TAYLCUPP8QbKEvsDVJnZ` |  | short-stack |
| Ice shop owner |  | `TAYLCUPP8QbKEvsDVJnZ` |  | job-security |
| Trucker |  | `BIDecpCwOWfm9O9hqJ2Q` |  | short-stack, business-meh |
| Gold Suit Man | Money Mike | `0CMJAmlZa2gMxKuJObfG` |  | business-is-good, cut again for an-arm-and-a-leg, off-the-table, now-with-ham (the same recording as in business-is-good) |
| Fire Chief |  | `U0xH5XqH9N0NawL9bdEo` |  | job-security |
| Brenda (fire crew, restaurant manager) |  | `hgnWqggl2GuD6Xmc3ymR` | flat | job-security, nugget |
| Business Meh's assistant |  | `hgnWqggl2GuD6Xmc3ymR` |  | business-meh |
| Kevin |  | `wGkprrTXgBM5EC3Znt6U` | gleeful | job-security |
| Baker |  | `UEw8Jol3Z7Kb3TdaL0BQ` |  | job-security |
| Dispatcher |  | `fOHhBwjTJaMPR3NdVGeP` |  | job-security |
| Business Meh | Patrick | `QfWDA4yqzh5toI9L6KNS` |  | business-meh, arms-length (stand-in), off-the-table |
| Nug the nugget |  | `4NJLA7OQNVkeKe4jVdHw` |  | nugget |
| Fry |  | `YUV6QMQkHFvJu0y8DX2t` | tired | nugget |
| Dylan |  | `B6uUx2p7cRgxseOUyP6P` | checked out | nugget |
| The chosen nugget |  | `RDSy0QN68yhrjuOgqzQ4` | overjoyed | nugget |

A few ids serve two characters. An empty voice name means that only the id was kept. The ids of the seven other speakers in `noise-complaint` were not kept.

## Voices made with Kokoro

[Kokoro](https://pypi.org/project/kokoro-onnx/) is an open speech model that runs on your own computer. The finished recordings are in each film under `vo/`, with their words and lengths in `vo/lines.json`. `setup_avatar_film.py` does not read them: it makes the same recordings again, as wav files, from each film's `voices.py`. Speed 1 is normal. Pitch is in semitones, by playing the recording faster or slower.

| Character | Kokoro voice | Speed | Pitch | Films |
|---|---|---|---|---|
| Mr. Finley | `am_onyx` | .75 to .92, shouting 1.1 | | fish-businessman, the-other-side, on-fire, in-my-way, burger-crash, eel-cave, final-form, wanted, bass-pike-and-roe (speed 1 to 1.08) |
| His boss | `bf_emma` | .90 to .95 | | fish-businessman, on-fire, in-my-way, final-form, bass-pike-and-roe (.86) |
| Dave | `am_liam` | .90 | | fish-businessman, on-fire, in-my-way |
| Mr. Finley's children | `af_nova`, `af_bella` | .92, .90 | +3.2, +5.5 | eel-cave, wanted |
| Mr. Finley's children's mother | `af_heart` | .86 | -1 | wanted |
| Dry Eye Eel | `bm_lewis` | .68 to .88 | -1.3 | dry-eye-eel, gummy-money, burger-crash, eel-cave, final-form, blind-spot, tracksuit-suits, bear-trap, dry-clean-only |
| Tracksuit Crab | `bm_lewis` | .92 | -2.5 | gummy-money, gummy-hoard, burger-crash, goose-toothpaste, final-form, tracksuit-suits, dry-clean-only |
| The crab's wife | `bf_isabella` | .92 | | gummy-hoard, final-form |
| Teen crab | `bm_daniel` | .95 | +2 | gummy-hoard, goose-toothpaste, final-form |
| Four-year-old crab | `bf_lily` | .92 | +4.5 | gummy-hoard, goose-toothpaste, final-form |
| Manhole Man, called Sewer Man here | `bm_george` | .80 to .95 | | sewer-man, final-form |
| Deb, at every counter | `af_kore` | .95 | | sewer-man, dry-eye-eel, gummy-money, one-seat, final-form |
| Gnomes | `am_puck`, `am_fenrir`, `bm_fable`, `am_echo`, `bm_lewis` | .85 | played faster | sewer-man |
| The gnome who speaks | `bm_fable` | .95 | +7 | final-form |
| Spaghetti Hands | `am_michael` | .70 to .88 | | spaghetti-hands, final-form, blind-spot |
| The cop | `am_onyx` | .86 | | spaghetti-hands |
| Bean Can Woman | `af_heart` | .80 to .92 | | bean-can-woman, final-form, not-beans, blind-spot |
| Barb, checkout 1 | `af_sarah` | .86 | -1 | not-beans |
| Her husband | `am_puck` | .95 | | bean-can-woman |
| Channel 8 News Anchor | `bm_george` | .86 to .92 | | bean-can-woman, final-form |
| Old lady at the crossing | `bf_isabella` | .72 | | the-other-side |
| Woman on the roof, train passenger | `af_nova` | .90 | | on-fire, in-my-way |
| Train announcer | `af_kore` | .90 | | in-my-way, final-form |
| Llamas: top, middle, bottom | `am_michael`, `am_puck`, `am_onyx` | 1, 1, .92 | +1, +3.5, -3 | one-seat |
| Giraffe | `bm_george` | .92 | -1.5 | one-seat |
| Jester Anteater | `bm_fable` | .98, in panic 1.12 | +.8, in panic +3.5 | force-of-habit |
| Baker | `bf_isabella` | .92 | | force-of-habit |
| Guard | `am_michael` | 1 | -1 | force-of-habit |
| Man with the chicken | `bm_daniel` | 1 | | force-of-habit |
| Mother, baby | `bf_emma`, `af_bella` | .98, .90 | baby +6.5 | force-of-habit |
| The king | `bm_george` | .90 | -2.5 | force-of-habit |
| Firefighter | `am_fenrir` | .80 to .95 | | final-form |
| Burger ad, Gummy Boogers ad | `am_eric`, `af_bella` | 1.05 | | final-form |
| Mr. Noon | `am_fenrir+am_onyx` | .84 | -1 | lunch-ends-at-two, shrimp-dance, say-it-out-loud, time-out |
| First officer | `am_eric` | 1.12 | 1, lift 3 | root-cause, the lead in please-hold; i-dont-know at .84 to 1.02 |
| Second officer | `af_sky+bf_lily` | 1.05 | lift 2.5 | root-cause, sung in please-hold; i-dont-know |
| Third officer | `am_liam+am_michael` | 1.05 | | singing in please-hold, one line in i-dont-know |
| The big officer | `am_onyx+bm_lewis` | see `voices.py` | | please-hold, i-dont-know |
| The noisy man | `am_puck+am_fenrir` | .85 | 1, lift 4.5 | root-cause |
| The bullet tree | `bf_isabella+bf_emma` | .92 | -3 | root-cause |
| Burglar | `am_puck` | 1.05 | 1.5 | root-cause, one note in please-hold |
| Second burglar | `am_adam` | 1.02 | -1 | market-price |
| The man in the coat | `am_echo` | .92 | -1.5 | market-price |
| Doreen | `af_sarah+af_kore` | .90 | -1 | lunch-ends-at-two, shrimp-dance, say-it-out-loud, time-out |
| Vice Principal Void | `bf_emma+bm_lewis` | .86 | -2, and an octave lower under it: `under()` in [`voices.py`](films/time-out/film/voices.py) | time-out, spoken and sung in [living-records](films/living-records/) |
| Businessman, later a goat | `bm_george` | .86, .95 | | hold-the-pastrami, sung in say-it-out-loud |
| Madame Hem | `bf_isabella` .5 + `bf_emma` .5 | .80 to .86 | -1.2 | how-do-i-look, please-hold |
| The captain, later a duck | `bm_george+am_michael` | .92 | -1.5 | in-flight-meal |
| Flight attendant, later an ostrich | `af_heart+bf_emma` | .95 | | in-flight-meal |
| Businessman, later a hen | `am_michael+am_puck` | .83 | +1 | in-flight-meal |
| Juggernaut | `af_river` .6 + `af_heart` .4 | .70 to .92 | -2 | i-dont-know |
| Fat Rat | `bm_fable` | .90 | +1.5 | mood-lighting, cant-stop-the-magic |
| The man at the skate park | `am_michael+am_echo` | .90 to .96 | -1.5 | cant-stop-the-magic |
| Bro | `af_nova` .7 + `af_nicole` .3 | .92 | -0.5 | cant-stop-the-magic |
| Dude | `am_onyx` .6 + `am_puck` .4 | 1.0 | -0.5 | cant-stop-the-magic |
| Disco Toad | `am_onyx+am_michael` | .80 | -3 | mood-lighting |
| Hotel clerk | `bf_emma` | .95 | | mood-lighting |
| The delivery man | `am_onyx+am_michael` | .92 | -0.5 | housewarming |
| Melikoi at seven | `am_puck` | .82 | +2.5, lift +2 | fresh-pasta |
| His mom | `af_nicole` | .85 | | fresh-pasta |
| School photographer | `bm_george` | .85 | | fresh-pasta |
| School janitor | `am_michael` | .88 | | fresh-pasta |
| Pizza cook | `am_fenrir+am_onyx` | .86 | -1 | i-saw-that. Shouting in tonys-pizza: [`shout.py`](films/tonys-pizza/film/shout.py) |
| Rug Exchange salesman | `am_puck` .6 + `am_eric` .4 | .80 to 1.05 | shouted | rug-exchange, made with [`sell.py`](films/rug-exchange/film/sell.py) |
| Dennis the moth, selling | `af_aoede+af_sky` | 1.05 to 1.20 | -3, pushed | dennis-attorney-at-law, made with [`dennis_vo.py`](films/dennis-attorney-at-law/film/dennis_vo.py) |
| Gary, selling | `af_aoede+af_sky` | .90 to 1.05 | -3, pushed | garys-snacks, made with [`say_ads.py`](films/garys-snacks/film/say_ads.py) |
| Dot, selling | `af_bella+bf_lily` | .95 to 1.10 | +1, pushed | suds-and-duds, made with `say_ads.py` |
| Brenda the Teller, selling | `af_bella+af_sky` | .90 to 1.00 | -2, flat | first-national-bank, made with `say_ads.py` |
| Doreen, selling | `af_sarah+af_kore` | .80 to 1.00 | -1 | doreens-diner, made with [`vo3.py`](films/doreens-diner/film/vo3.py) |
| Bernard, who owns Chez Bernard (new, sung only) | `bm_daniel+am_fenrir` | .7 to 1.05 | sung, G3 to E flat 5 | now-with-ham, made with [`song.py`](films/now-with-ham/film/song.py) |
| The Sole Mates salesman | `am_michael` .6 + `bm_fable` .4 | .85 to .92 | shouted, with a wobble | sole-mates-shoes, made with [`vo3.py`](films/sole-mates-shoes/film/vo3.py) |
| The guy of the Gummy Bear Emporium | `am_puck` .65 + `am_liam` .35 | .80 to 1.32 | pushed | gummy-bear-emporium, made with [`vog.py`](films/gummy-bear-emporium/film/vog.py); bear-trap, [`vo_trap.py`](films/bear-trap/film/vo_trap.py) |
| The regular guy | `am_eric` .6 + `am_echo` .4 | .84 to 1.20 | up to +3, with a wider tune | a-regular-guy, made with [`vor.py`](films/a-regular-guy/film/vor.py) |

`voices.json` has only the ElevenLabs voices. Manhole Man and Spaghetti Hands have ElevenLabs voices in the other films, so they sound different there, and new lines for those films use the voices below.

### The ElevenLabs cast in Kokoro

Used by `record_line.py --character`, from [`voices-kokoro.json`](voices-kokoro.json). They were chosen by measuring likeness, pitch and pace against the old recordings, not by ear, so they are a starting point: change any that sounds wrong. `a+b` is an even blend of two voices. Lift raises the voice without making the speaker sound smaller. "Loose" marks a voice with no close match, and the Mailman, who has no old recording to compare with. Shrimp Detective has the voice of the Root Cause episode, with its tone curve, which brings him closer to the old recordings.

| Character | Kokoro voice | Speed | Pitch | Lift | |
|---|---|---|---|---|---|
| Shrimp Detective | `am_michael` | 0.82 | -1 |  | tone |
| Moray Eel / Chief Eel | `am_michael+am_onyx` | 0.87 | +2 |  |  |
| Cheeto Clown | `am_adam+am_puck` | 0.72 |  |  |  |
| The client with the pearls | `af_heart+bf_lily` | 0.72 |  |  |  |
| Eye Witness | `af_nicole` | 0.88 | -1 |  |  |
| Melikoi | `am_liam` | 0.72 |  |  |  |
| Spaghetti Hands | `am_fenrir+am_santa` | 0.78 |  |  |  |
| Salandra | `af_jessica+af_kore` | 0.72 |  |  |  |
| Hot dog vendor | `am_eric+bm_lewis` | 1.05 |  |  | loose |
| Doctor | `bm_lewis` | 1.06 | +1 |  | loose |
| Surgeon | `af_nicole` | 1.13 | -1 |  |  |
| Psychiatrist | `bm_daniel+bm_lewis` | 0.98 |  |  |  |
| Rocket scientist | `af_alloy+bf_isabella` | 0.88 | +2 | +5 |  |
| Frog boss | `bm_george+bm_lewis` | 1.09 | +1 |  |  |
| Frog dealer | `am_echo+am_puck` | 0.72 | +3 |  |  |
| Big frog | `am_onyx+bm_lewis` | 0.72 | -4 |  |  |
| Small frog | `am_fenrir` | 0.72 | +1 |  |  |
| Tourist | `am_eric+am_michael` | 0.9 | +2 | +5.5 |  |
| Dennis the moth | `af_aoede+af_sky` | 0.94 | -3 |  |  |
| Manhole Man | `am_onyx+am_santa` | 0.83 | +1 |  |  |
| Denise's bottom duck | `am_onyx+am_santa` | 0.93 | +1 |  |  |
| Sushi Man | `am_echo` | 0.85 |  |  |  |
| Pig Man | `am_eric+am_liam` | 0.99 | +1 |  |  |
| Granny | `am_echo+am_santa` | 0.78 | +2 |  |  |
| Gym guy | `am_eric+am_fenrir` | 0.72 |  |  |  |
| The Gamer | `am_fenrir+am_santa` | 0.72 |  | +5 |  |
| The kicker | `bm_george` | 1.03 | +1 |  |  |
| Nelson | `af_nova+af_river` | 0.94 | -1 |  | loose. Used in an-arm-and-a-leg |
| Dot | `af_bella+bf_lily` | 0.92 | +1 |  |  |
| Kaylee | `af_kore+bf_lily` | 0.72 | -1 |  | loose |
| Taco Shoes Guy | `am_fenrir+am_liam` | 0.96 |  |  |  |
| Brenda the Teller | `af_bella+af_sky` | 0.78 | -2 |  |  |
| Nana | `am_onyx+am_santa` | 0.95 | +4.5 |  |  |
| Haunted Blender | `am_santa+bm_george` | 0.72 | +1 |  |  |
| Todd | `bm_george` | 0.92 | +2 |  | loose |
| Gary | `af_aoede+af_sky` | 1.01 | -3 |  |  |
| Denise | `af_aoede+af_nicole` | 0.86 | +2 |  |  |
| Waiter | `bm_george+bm_lewis` | 0.82 | -1 |  |  |
| Judge Berber | `af_nicole` | 0.9 | -4 |  |  |
| The Prosecutor | `bf_isabella+bf_lily` | 0.93 | +1 |  |  |
| Bailiff | `af_aoede+bf_isabella` | 0.93 | +2 |  | loose |
| Ghost Toaster | `am_liam+bm_george` | 0.72 | -2 |  | loose |
| Haunted fridge | `am_santa+bm_george` | 0.72 | +1 |  | loose |
| Bowl announcer | `am_adam+am_santa` | 0.72 |  | +5.5 | loose |
| FBI lead agent | `am_santa` | 1.23 | +1 |  | loose |
| FBI agent one | `am_fenrir` | 0.72 | -1 |  |  |
| Mall cop | `af_aoede+af_sky` | 1.09 | -3 |  |  |
| Border officer | `am_liam+am_michael` | 0.92 |  |  |  |
| City cop | `af_sky+bf_lily` | 0.89 |  |  |  |
| Security guard | `af_nicole` | 1.09 | -1 |  | loose |
| The Snail | `am_michael+bm_lewis` | 0.99 | +1 |  |  |
| The seagull | `am_michael+bm_lewis` | 0.97 | +1 |  |  |
| The Zebra | `bm_lewis` | 0.83 | +2 |  |  |
| Pancake Man | `am_fenrir+bm_lewis` | 0.72 |  | +6.5 |  |
| Office man | `am_fenrir+bm_lewis` | 0.74 |  | +8 |  |
| Businessman in the diner | `am_michael+am_puck` | 0.83 | +1 |  |  |
| Foodie | `af_heart+af_jessica` | 0.78 |  |  |  |
| Ice shop owner | `af_jessica+af_sky` | 0.81 |  | +9 |  |
| Trucker | `am_liam+am_santa` | 0.93 | +1 |  |  |
| Gold Suit Man | `bm_george` | 0.73 |  | +9 |  |
| Fire Chief | `am_puck+bm_fable` | 1.03 | -1 |  |  |
| Brenda (fire crew, restaurant manager) | `af_heart+bf_lily` | 1.25 | -1 |  |  |
| Business Meh's assistant | `af_river+bf_lily` | 1.04 | +3 |  | loose |
| Kevin | `am_michael+bm_fable` | 0.98 |  |  |  |
| Baker | `am_puck+bm_lewis` | 0.72 |  | +9 |  |
| Dispatcher | `af_alloy+af_bella` | 0.73 |  |  | loose |
| Business Meh | `am_liam+bm_fable` | 0.86 | -1 |  |  |
| Nug the nugget | `af_alloy+af_sarah` | 0.87 | -1 | +7.5 |  |
| Fry | `am_adam+am_puck` | 0.72 |  |  |  |
| Dylan | `am_fenrir+bm_lewis` | 0.72 |  |  |  |
| The chosen nugget | `am_fenrir+am_liam` | 0.72 | -1 | +9 |  |
| Mailman | `am_puck` | 1 |  |  | loose |

## Cutting recordings

- The word times in a transcript can run up to 0.4 s late. Find where the voice starts from its loudness, cut 0.05 s before that, and check that the recording is silent just before each cut. `cutvo.py` and `gaps.py` in `served-cold` do this.
- With ffmpeg, put `-ss` before `-i` when you add fades, or the pieces come out silent.
- Lip sync comes from `lips.py`: loudness sets how far the mouth opens, the words in `words.json` set the shape.

## Terms

The recordings in `vo/` are ElevenLabs output, except in the [films recorded with Kokoro](#voices-made-with-kokoro), so their use falls under the [ElevenLabs terms](https://elevenlabs.io/terms-of-use) and its prohibited use policy. The Kokoro model and voices are under Apache-2.0. See [CREDITS.md](CREDITS.md).
