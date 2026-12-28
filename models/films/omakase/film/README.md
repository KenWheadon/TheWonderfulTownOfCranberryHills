# Sushi master shared kit (from "Make combat sushi chef short")
Unpack to ~/w/film-pack, point `human` and `mpfb` at the film kit's folders, copy `ph/` to ~/w/dl/ph, `mocap/` to ~/w/mocap, `animals/` to ~/w/animals. Python 3.13, `bpy==5.3.1`.
`people.chef()` is the chef, `props.knife()/sushi(kind)/Poof(at, time, frames)` the rest; `actor.Actor(person, clip, at, yaw, hands=...)` plays motion capture, `film.py` + `shots.py` show it all in use.

- Poses: `Actor` takes hand targets (`at`, `dir`, `palm`, `grip`), `look`, and `time` keys for slow motion. `actor.blade_hand` grips the knife.
- More motion: clone una-dinosauria/cmu-mocap; `mocap.clip('88_06')` reads and caches a clip. `sticks.py` draws previews.
- Animals: `animals.animal(name)` or `animals.soldier(name)` with a helmet. `LIST` shows how to add more from animaJS.
- Credits owed: animals by maxliebscher (animaJS, MIT) and henry-luo (polyanimal, MIT); bear geometry generated with Tripo Studio; seal by Mirada, "3 Dreams of Black" (Apache-2.0); motion from mocap.cs.cmu.edu, created with funding from NSF EIA-0196217. People and textures: MakeHuman and Poly Haven, CC0.
- This is also the full source of the fight short "Omakase": `film.py draft --shot S05` renders one shot, `mix.py out.wav` makes the sound (effects in `sfx/`, music synthesised), `story.py out.png` lays out the storyboard.
