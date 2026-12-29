"""record.py [line ...] : the lines of HOUSEWARMING with Kokoro, through models/tools/record_line.py.
Set REPO to the repository folder, then run from the working folder made by setup_film.py."""
import subprocess,sys,os
R=os.environ.get('REPO') or sys.exit('Set REPO to the folder of the repository.')
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CH=dict(c='Fire Chief',d='Delivery man',v='Hot dog vendor',g='Pig Man')
L=dict(c1="Long shift.",c2="I need furniture.",c3="Start small. One throw pillow.",d1="Throw pillow.",d2="Sign here.",
 c4="A nightstand.",c5="I said a NIGHT stand.",v1="It's night.",c6="Go big. A two-seater.",g1="Two seats... One me.",
 c7="One me.",g2="Perfect.",c8="Ahhh. Home.",v2="Got a light?",c9="Allow me.",c10="Oh my God... FIRE!",
 d3="Same time tomorrow?",c11="Same time tomorrow.")
P=dict(g1=.45,c3=.45,c6=.45,c10=.5,c8=.45)
SP=dict(d1=.86,d2=.88,d3=.86,v1=.84,g2=.80,c7=.88,c11=.90,c2=.92)
def one(k):
    a=[sys.executable,f'{R}/models/tools/record_line.py',W,k,L[k],'--assets',f'{R}/workspace/avatar-assets','--redo','--pause',str(P.get(k,.35)),'--character',CH[k[0]]]+(['--speed',str(SP[k])] if k in SP else [])
    r=subprocess.run(a,capture_output=True,text=True); print(r.stdout.strip(),r.stderr.strip()[-400:])
if __name__=='__main__': [one(k) for k in(sys.argv[1:] or L)]
