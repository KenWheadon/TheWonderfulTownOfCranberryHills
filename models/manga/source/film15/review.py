"""review.py OUT.pdf SCRIPT.md : one light PDF for reading on a phone: the script first, then the rough lettered pages cut to 7 x 10 in"""
import sys,io,re,os,html,glob,img2pdf
from PIL import Image
import trim
from pypdf import PdfWriter,PdfReader
D=os.path.expanduser('~/w/roughpages15/'); T=open(sys.argv[2]).read(); rows=re.findall(r'^\| (\d\d) \| (.*) \|$',T,re.M); e=html.escape
own=re.search(r"## Lines that are not in Ken's story\n\n(.*?)\n\n##",T,re.S).group(1)
from reportlab.platypus import SimpleDocTemplate,Paragraph,KeepTogether,HRFlowable,Spacer
from reportlab.lib.styles import ParagraphStyle as PS
from reportlab.lib.units import inch
X=lambda s:e(s,quote=False); B=PS('b',fontName='Helvetica',fontSize=14,leading=19.5,spaceAfter=8); H1=PS('h1',parent=B,fontName='Helvetica-Bold',fontSize=28,leading=34); H2=PS('h2',parent=B,fontName='Helvetica-Bold',fontSize=17,leading=22,spaceBefore=12); NB=PS('n',parent=B,fontName='Helvetica-Bold',textColor='#e23426',spaceAfter=1); LI=PS('l',parent=B,leftIndent=24,bulletIndent=4,spaceAfter=2)
F=[Paragraph('Tunnel Vision',H1),Paragraph('Volume 3, chapter 3 (chapter 15 in all), script and rough pages. 36 pages with the cover, 71 to 106 in the book. Drawn again to your third round of notes, December 31, 2026.',B),Paragraph('Not in your story',H2),Paragraph(X(own),B),Paragraph('Script',H2)]
for n,t in rows: F.append(KeepTogether([HRFlowable(width='100%',color='#cccccc',thickness=.7,spaceBefore=5,spaceAfter=4),Paragraph(('Cover' if n=='00' else f'Page {int(n)}')+f' <font color="#777777" size="11">({trim.FIRST["15"]+int(n)})</font>',NB)]+[Paragraph(X(x),LI,bulletText=f'{k}.') for k,x in enumerate(re.sub(r'^Cover\. ','',t).split(' / '),1)]))
SimpleDocTemplate('/tmp/pdf/s.pdf',pagesize=(7*inch,10*inch),leftMargin=.55*inch,rightMargin=.55*inch,topMargin=.55*inch,bottomMargin=.55*inch).build(F)
N=5; INK,PAPER,RED,BLUE=(9,9,9),(255,255,255),(226,52,38),(24,98,222); mix=lambda a,b:[tuple(round(p+(q-p)*i/N) for p,q in zip(a,b)) for i in range(N+1)]
COL=list(dict.fromkeys(mix(INK,PAPER)+mix(INK,RED)+mix(RED,PAPER)+mix(INK,BLUE)+mix(BLUE,PAPER))); pal=Image.new('P',(1,1)); pal.putpalette([v for q in COL for v in q]+list(PAPER)*(256-len(COL)))
P=[]
for f in sorted(glob.glob(D+'[0-9][0-9].png')):
    im=Image.open(f).convert('RGB').crop([round(v) for v in trim.cut(trim.FIRST['15']+int(f[-6:-4]))]).resize((910,1300),Image.LANCZOS); b=io.BytesIO(); im.quantize(palette=pal,dither=0).save(b,'PNG',optimize=True); P.append(b.getvalue())
open('/tmp/pdf/p.pdf','wb').write(img2pdf.convert(P,layout_fun=img2pdf.get_layout_fun((img2pdf.in_to_pt(7),img2pdf.in_to_pt(10)))))
w=PdfWriter(); [w.append(PdfReader('/tmp/pdf/'+n)) for n in('s.pdf','p.pdf')]; w.add_metadata({'/Title':'Shrimp Detective, chapter 15: Tunnel Vision (rough)'}); w.write(sys.argv[1]); print(len(w.pages),'pages',len(P),'drawn',round(os.path.getsize(sys.argv[1])/1e6,1),'MB')
