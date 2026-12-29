# look.sh S01:.2,.9 ... : stills at those moments, two shots at once, and one sheet of them: out/look.jpg
cd ~/w; mkdir -p log; rm -rf look; printf '%s\n' "$@" | xargs -P${JOBS:-3} -I{} sh -c 'x={}; timeout 500 python3 film/film.py ${MODE:-board} --shot ${x%%:*} --at ${x##*:} --out look --res ${RES:-640x360} --spp ${SPP:-6} --threads 2 > log/l_${x%%:*}.log 2>&1 || echo FAIL {} $(grep -a "Error\|line" log/l_${x%%:*}.log | tail -3)'
python3 - <<'P'
import glob; from PIL import Image
F=sorted(glob.glob('look/*/S*/0*.png')); I=[Image.open(f).convert('RGB') for f in F]; w,h=I[0].size; C=3 if w>400 else 6; o=Image.new('RGB',(w*C,h*((len(F)+C-1)//C))); [o.paste(i,(w*(k%C),h*(k//C))) for k,i in enumerate(I)]; o.save('out/look.jpg',quality=88); print(F)
P
