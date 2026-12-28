# Wiki portraits and cameos

The citizen pictures and the cameo sprites in the wiki (`wiki/art/`) are rendered from the films' own character code with Blender as a Python module, the same way the films are. Nothing here is drawn by hand.

1. Build a workspace for every film the job lists name, with `python3 models/tools/setup_film.py FILM --to ~/cranberry-ws/FILM`. Portraits don't need the Poly Haven sets, so it's fine if those downloads fail. The pose clip `37_01.bvh` has to be in each workspace's `cmu/data/037/`; copy it from second-opinion if a film didn't fetch it.
2. Render: `PY=path/to/python-with-bpy WS=~/cranberry-ws OUT=out wiki/render/run.sh wiki/render/portraits.txt`, then the same with `cameos.txt`. Each line is `id|code folder|build code|pose.py options`; `@b/file.py` runs a longer build from `b/`. A picture that already exists is skipped, so delete one to redo it.
3. Pack: `python3 wiki/render/pack.py out` writes the WebP files and `heights.json`.
4. Rebuild the site: `python3 wiki/build_site.py`.

Citizens with no 3D model in the repo yet (Mr. Finley, Dry Eye Eel, Tracksuit Crab, Manhole Man, The Bowl, Gummy Bears, Gnomes, Bean Can Woman, Channel 8 News Anchor, Regular Lawyer, Jester Anteater, Linda, Goosepaste Family, The Mailman, The Bailiff, The Bowl Announcer) keep a still from their first episode. Manhole Man has code, but it needs the manhole cover from Poly Haven. Some pictures are the character as the code builds it before a scene adds props: Spaghetti Hands has no spaghetti, the Snail carries no loot, and Daniel stands in the rest pose.
