# Fresh Pasta (Melikoi): how to render it again
Built on the Noise Complaint code, with `setup_film.py noise-complaint`. `setup_film.py fresh-pasta` puts everything in place.
- `film/shots.py`: the shot list (26 shots, 1:26). Change one shot, delete its folder in `out/draft/`, render again.
- `film/pasta.py`: young Melikoi (`kid`), his mom (`mom`, `own_eyes=True` gives her eyes their own glow), the photographer with his beret, the janitor; the kitchen (`kitchen(evening)`), cereal, lunch box, fridge with the photo; the gym, step box, tripod camera, rubber birdie, mop and bucket; the title card.
- `film/film.py`: the sets `kitchen`, `evening` and `gym`; `held=[dict(who,hand,thing,...)]` puts a prop from `pasta.py` in a hand; `mop` and `flash` in a shot's world; `shut` in a face closes the eyes and `open` opens them again.
- Roles: `m` is the one whose eyes glow and fire (`who='mom'` makes it Mom), `o` Mom, `p` the photographer, `j` the janitor.
- `film/gen/kidphoto.png` is the photo on the fridge, cut from the flash moment in S19, 3.75 s in (box 228,10,540,416). Cut it again if S19 changes.
- `film/shrimp.py` takes `shape`, `dress`, `neck`, `plain` and `drop` for a child shrimp in a suit.
- `film/board.sh S03 S19` stills; `film/story.py OUT.jpg` storyboard; `film/chunk.sh` renders whatever is missing; `film/mix.py out/mix.wav` sound; `film/join.sh` makes the mp4.
- Every person stands: the only clips are standing and walking.
Motion data: mocap.cs.cmu.edu, NSF EIA-0196217.
- One moment, one shot: when the camera stays on the same person through a beat (eyes shut, then the flash), keep it in one shot rather than cutting between two takes of the same framing, which shows as a jump.
