"""record.py [line ...] : the lines of the film with Kokoro, through models/tools/record_line.py.
Set REPO to the repository folder, then run from the working folder made by setup_film.py."""
import subprocess,sys,os
R=os.environ.get('REPO') or sys.exit('Set REPO to the folder of the repository.')
CH=dict(r='Fat Rat',t='Disco Toad',h='Hotel clerk',o='Office man',n='Nana',c='Fire Chief',k='Kevin',p='City cop')
L=dict(r1="Tonight, I read a lovely book.",t1="By candlelight.",r2="We are out of matchbooks.",t2="And it's so dark in here.",r3="Excuse me. Do you have a matchbook?",o1="I have a lighter.",t3="No ambiance.",r4="Is that a matchbook?",n1="It's a blowtorch, dear.",t4="So close.",c1="You want something lit? We'll light ANYTHING on fire!",c2="Hydrant!",c3="Kevin!",k1="Thanks, Chief!",r5="We need a matchbook. For the ambiance.",c4="Matches? Sir. Those are dangerous.",r6="Maybe there are no matchbooks.",t5="Hotel.",r7="Matchbooks.",h1="Matchbooks are for guests.",r8="Then we are guests.",h2="Wonderful. That's four hundred dollars.",h3="Hello, police? They took the ambiance.",t6="Ambiance.",r9="Chapter one. Nobody paid for the hotel.",t7="Ooh. A mystery.",p1="You didn't pay for the hotel. That's a crime.",r10="No spoilers.")
P=dict(c4=.55,h2=.45,h3=.7,r9=.5,r10=.3,p1=.45,r5=.4,t7=.45); SP=dict(r7=.70,t5=.70,t6=.68,r6=.84,t7=.74,c4=.92)
def one(k):
    a=[sys.executable,f'{R}/models/tools/record_line.py',os.path.expanduser('~/w'),k,L[k],'--assets',f'{R}/workspace/avatar-assets','--redo','--pause',str(P.get(k,.35)),'--character',CH[k[0]]]+(['--speed',str(SP[k])] if k in SP else [])
    print(subprocess.run(a,capture_output=True,text=True).stdout.strip())
if __name__=='__main__': [one(k) for k in(sys.argv[1:] or L)]
