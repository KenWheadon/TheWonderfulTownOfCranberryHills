# NO STANDING: how to rebuild
Put this folder at ~/w/film with the kit's `human/`, `mpfb/` and `library/` (linked as `lib`) inside, `vo/` and `sfx/` at ~/w/, and Poly Haven items in ~/w/dl/ (`getph.py t:worn_asphalt t:concrete_pavement_02 t:brushed_concrete t:red_brick h:kloofendal_48d_partly_cloudy_puresky m:street_lamp_01 m:tree_small_02 m:fire_hydrant m:metal_trash_can m:planter_box_01`). Python 3.13 with bpy 5.x, numpy, pillow, scikit-image. The CMU mocap clone path is `CM` in mocap.py.
- shots.py: the script as data. film.py: builds and renders a shot (board, draft, final). run.py: the carpet.
- board.sh S01 S02: stills. t.sh S57:1,3: moments. chunk.sh: the whole draft, resumable. card.py: end card. story.py: storyboard. mix.py: sound. join.sh: the movie, under 20 MB.
