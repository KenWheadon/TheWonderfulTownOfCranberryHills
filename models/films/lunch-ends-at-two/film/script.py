"""script.py OUT.md : the script, written out from the shot list"""
import bpy,sys,os,re; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,TOTAL
L=['# Lunch Ends at Two','',f'A Cranberry Hills episode. {len(SHOTS)} shots, {int(TOTAL//60)} min {TOTAL%60:.0f} s, plus an end card.','',
'**Mr. Noon** is a gunslinger with a clock for a head. He is sure that he is never late: if the clock disagrees, he changes the clock. He wants a bowl of soup.','',
'**Doreen** has worked at the diner for a very long time. Her hair is a beehive, with bees. She has never hurried.','',
'**A man with a slice of pie.** Also in the diner: the **Moray Eel**, with a ketchup bottle that will not give. Outside: **Pig Man**, on the tandem.','',
'| Shot | Name | Seconds | Picture | What happens |','|---|---|---|---|---|']
for i,s in enumerate(SHOTS): L.append(f"| {i+1} ({s['id']}) | {s['name']} | {s['s']:.1f} | {s['size']} | {s['what']} |")
L+=['','## Voices','','Recorded with Kokoro, on the machine that made the film. No ElevenLabs credits were used.','','- Mr. Noon: `am_fenrir+am_onyx`, speed 0.84, pitch -1','- Doreen: `af_sarah+af_kore`, speed 0.90, pitch -1','- Man with pie: the Trucker\'s settings from the voice guide','- Cuckoo: no voice. Two little organ pipes, made in code, so it cannot be heard as a word','','Every sound effect and all the music is made by `film/mix.py`, from nothing.','']
open(sys.argv[1],'w').write('\n'.join(L)); print(len(SHOTS))
