"""record.py [line ...] : the lines of HOUSEWARMING with Kokoro, through models/tools/record_line.py.
Set REPO to the repository folder, then run from the working folder made by setup_film.py."""
import subprocess,sys,os
R=os.environ.get('REPO') or sys.exit('Set REPO to the folder of the repository.')
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CH=dict(c='Fire Chief',d='Delivery man',v='Hot dog vendor',g='Pig Man')
L=dict(c1="Thirty years of fires.",c2="Tonight, I just want to sit down.",c3="I need furniture.",c4="Furniture? I need everything. Start small.",
 d1="Evening, Chief. Same as last night?",c5="I've never ordered furniture in my life.",d2="One throw pillow.",c6="A nightstand.",d3="One nightstand.",
 c7="That's a hot dog stand.",v1="It's night.",v2="I'm standing.",c8="A love seat.",d4="One love seat.",c9="I ordered a love seat.",g1="I love this seat.",
 c10="Close enough.",c11="All it needs now... is a fireplace.",c12="Fire.",c13="Place.",c14="Oh my God... FIRE!",d5="Same time tomorrow, Chief?")
P=dict(c4=.45,d1=.45,c11=.55,c14=.5)
SP=dict(c1=.92,c2=.92,c3=.92,d2=.88,d3=.88,d4=.88,d5=.88,v1=.82,v2=.80,g1=.86,c10=.88,c12=.80,c13=.80,c5=.95)
def one(k):
    a=[sys.executable,f'{R}/models/tools/record_line.py',W,k,L[k],'--assets',f'{R}/workspace/avatar-assets','--redo','--pause',str(P.get(k,.35)),'--character',CH[k[0]]]+(['--speed',str(SP[k])] if k in SP else [])
    r=subprocess.run(a,capture_output=True,text=True); print(r.stdout.strip(),r.stderr.strip()[-400:])
if __name__=='__main__': [one(k) for k in(sys.argv[1:] or L)]
