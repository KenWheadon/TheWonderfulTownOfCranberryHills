# Sound effects

The films use 141 recorded effects. They came from the ElevenLabs sound effect generator, whose [terms](https://elevenlabs.io/sound-effects-terms) do not allow the files to be shared on their own, so only the list is here. `setup_film.py` writes an inaudible stand-in for each, and never overwrites a file of yours.

To fill them in, make or find a sound with that name and about that length, and save it as `sfx/NAME.mp3` in the workspace. [Freesound](https://freesound.org) has many under CC0. The mixers level each file themselves.

The names are short, so check how `mix.py` uses one if it is unclear. `films/sounds.json` has the list per film.

| Name | Seconds | Used in |
|---|---|---|
| alarm | 10.0 | on-my-break, nobody-in-my-house, business-is-good, business-meh |
| atm | 4.0 | on-my-break, nobody-in-my-house, business-is-good, business-meh |
| avalanche | 5.0 | 17 films, first in rug-pull-3 |
| beam | 8.0 | 14 films, first in ghost-toasters |
| bell | 2.0 | 23 films, first in tandem |
| bigcrunch | 2.0 | 18 films, first in rug-pull-2 |
| bikes | 25.1 | the-bowl |
| bikes1 | 25.1 | the-bowl |
| birds | 25.1 | 22 films, first in tandem |
| blender | 6.0 | 14 films, first in return-window |
| blorf | 4.0 | 17 films, first in loose-change |
| bongos | 12.0 | noise-complaint |
| boom | 4.0 | 22 films, first in omakase |
| boots | 12.0 | 18 films, first in omakase |
| brakes | 3.0 | 22 films, first in tandem |
| bray | 4.0 | nobody-in-my-house, business-is-good, business-meh |
| burp | 1.0 | 5 films, first in well-well-well |
| cards | 6.0 | 12 films, first in the-cut |
| carhit | 5.0 | business-is-good, business-meh |
| chain | 15.0 | 22 films, first in tandem |
| chaos | 10.0 | noise-complaint |
| chatter | 6.0 | business-is-good, business-meh |
| chew | 10.0 | 5 films, first in well-well-well |
| chips | 8.0 | the-bowl |
| chips1 | 5.0 | the-bowl |
| chop | 5.0 | 18 films, first in omakase |
| clang | 3.0 | 27 films, first in rug-pull |
| clicks | 5.0 | portable |
| clink | 2.0 | rugnarok |
| coins | 5.0 | 18 films, first in loose-change |
| collapse | 12.0 | rugnarok |
| corkin | 2.0 | well-well-well |
| crack | 3.0 | portable |
| crash | 5.0 | 23 films, first in tandem |
| creak | 5.0 | portable |
| cricket | 8.0 | 16 films, first in rug-court |
| croak | 5.0 | 12 films, first in the-cut |
| crowd | 10.0 | 15 films, first in return-window |
| crunch | 10.0 | 26 films, first in rug-pull |
| diamond | 5.0 | rugnarok |
| diner | 30.0 | nugget, business-meh, second-opinion, noise-complaint |
| door | 8.0 | 17 films, first in rug-pull-3 |
| duck | 5.0 | 19 films, first in omakase |
| fire | 30.0 | job-security |
| flamer | 4.0 | job-security |
| flap | 5.0 | the-bowl |
| flock | 10.0 | 5 films, first in duck-machine |
| flood | 15.0 | business-meh |
| flop | 3.0 | 19 films, first in loose-change |
| flush | 5.0 | on-my-break, nobody-in-my-house, business-is-good, business-meh |
| frog | 2.0 | 18 films, first in omakase |
| fryer | 25.1 | nugget, business-meh, second-opinion, noise-complaint |
| gallop | 8.0 | the-bowl |
| gallop1 | 6.0 | the-bowl |
| gavel | 5.0 | 14 films, first in rug-court |
| geyser | 12.0 | well-well-well |
| ghost | 6.0 | 16 films, first in return-window |
| goat | 2.0 | 18 films, first in omakase |
| gull | 4.0 | nugget, business-meh, second-opinion, noise-complaint |
| gulp | 2.0 | 25 films, first in omakase |
| guns | 8.0 | 18 films, first in omakase |
| hose | 15.0 | job-security |
| hum | 5.0 | 17 films, first in rug-pull-3 |
| impact | 3.0 | 24 films, first in omakase |
| inhale | 6.0 | 18 films, first in loose-change |
| jingle | 10.0 | nobody-in-my-house, business-is-good, business-meh |
| kaboom | 5.0 | 14 films, first in shell-company |
| kick | 3.0 | nobody-in-my-house, business-is-good, business-meh |
| llama | 2.0 | 18 films, first in omakase |
| mop | 3.0 | nugget, business-meh, second-opinion, noise-complaint |
| night | 30.0 | 6 films, first in al-dente |
| noodlepiano | 5.0 | finger-food, second-opinion, noise-complaint |
| oink | 1.0 | 22 films, first in tandem |
| ollie | 3.0 | 14 films, first in shell-company |
| panic | 15.0 | rugnarok |
| phone | 4.0 | 6 films, first in al-dente |
| pig | 3.0 | 18 films, first in omakase |
| pings | 4.0 | 19 films, first in omakase |
| pipeburp | 4.0 | well-well-well |
| poof | 3.0 | 26 films, first in omakase |
| pop | 6.0 | 24 films, first in tandem |
| powerdown | 6.0 | 14 films, first in ghost-toasters |
| putt | 6.0 | the-bowl |
| putt1 | 5.0 | the-bowl |
| putt2 | 6.0 | the-bowl |
| quack | 5.0 | 5 films, first in duck-machine |
| raisins | 3.0 | nugget, business-meh, second-opinion, noise-complaint |
| rattle | 8.0 | 15 films, first in duck-machine |
| register | 4.0 | 14 films, first in shell-company |
| reload | 6.0 | noise-complaint |
| resto | 30.0 | 5 films, first in duck-machine |
| revolver | 5.0 | 13 films, first in al-dente |
| rip | 8.0 | 15 films, first in rug-court |
| rise | 8.0 | finger-food, second-opinion, noise-complaint |
| roar | 12.0 | rugnarok |
| roll | 15.0 | 14 films, first in shell-company |
| room | 30.0 | 18 films, first in loose-change |
| rooster | 1.0 | 18 films, first in omakase |
| rumble | 5.0 | well-well-well |
| rustle | 3.0 | 26 films, first in rug-pull |
| safe | 8.0 | business-is-good, business-meh |
| scoot | 3.0 | nugget, business-meh, second-opinion, noise-complaint |
| scrape | 5.0 | 19 films, first in rug-pull |
| seal | 3.0 | 18 films, first in omakase |
| sewer | 25.1 | 17 films, first in rug-pull-3 |
| shing | 3.0 | 22 films, first in omakase |
| shovelbutt | 2.0 | well-well-well |
| sigh | 5.0 | 17 films, first in loose-change |
| siren | 6.0 | 16 films, first in ghost-toasters |
| siren1 | 10.0 | the-bowl |
| slide | 6.0 | nugget, business-meh, second-opinion, noise-complaint |
| slime | 6.0 | 5 films, first in on-my-break |
| slither | 15.0 | 19 films, first in rug-pull |
| slurp | 3.0 | 6 films, first in al-dente |
| smash | 5.0 | the-bowl |
| smash1 | 5.0 | the-bowl |
| sniff | 4.0 | business-meh |
| spag | 3.0 | 13 films, first in al-dente |
| splurt | 4.0 | nugget, business-meh, second-opinion, noise-complaint |
| squeal | 3.0 | 18 films, first in omakase |
| steam | 10.0 | job-security |
| street | 25.1 | 20 films, first in rug-pull |
| stretch | 5.0 | well-well-well |
| sword | 4.0 | 12 films, first in the-cut |
| tacostep | 4.0 | 14 films, first in shell-company |
| tap | 10.0 | 14 films, first in ghost-toasters |
| thud | 1.5 | 24 films, first in omakase |
| toaster | 3.0 | 14 films, first in ghost-toasters |
| tongue | 3.0 | 12 films, first in the-cut |
| tvfall | 5.0 | portable |
| twang | 2.0 | nugget, business-meh, second-opinion, noise-complaint |
| unravel | 6.0 | rugnarok |
| unroll | 4.0 | 18 films, first in rug-pull-2 |
| vend | 8.0 | 5 films, first in duck-machine |
| whoa | 4.0 | 18 films, first in omakase |
| whoosh | 2.0 | 28 films, first in omakase |
| wind | 12.0 | 19 films, first in omakase |
| wings | 10.0 | 14 films, first in rug-court |
| yank | 3.0 | 19 films, first in rug-pull |
| yeah | 1.1 | 18 films, first in omakase |
| yowl | 4.0 | business-meh |
