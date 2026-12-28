# Mood Lighting: notes from the build

- `shots.py` is the source shots (`S01` to `S24` from the first cut, `N1` to `N8` added for pace). `edit.py` picks a stretch of each and can punch in, zoom, shake or flash. `join.py` applies that to the finished pictures, and `mix.py` takes its times from the same list, so change a length in `edit.py` only. Shots that `edit.py` does not use are still in `shots.py`.
- The first cut was too slow. What fixed it: shorter shots, a payoff every few seconds and a chase. What was then undone: added explosion booms, and cuts so tight that lines had no room. End on the best line.
- `toad.py` starts from the Yakuza frogs' head, with warts grown on the finished skin and about 570 mirror tiles on top, plus tiles on the suit and hands. `rat.py` is a person with a big squashed head, a muzzle, buck teeth and a tail.
- The head meshes are built on first use and kept in `../t/`.
- `lips.py` and `words.json` drive the mouths. `record.py` needs `REPO` set to the repository folder.
