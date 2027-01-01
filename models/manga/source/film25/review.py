"""review.py OUT.pdf SCRIPT.md : one light PDF for reading on a phone: the script first, then the rough lettered pages cut to 7 x 10 in"""
import sys,io,re,os,html,glob,img2pdf,subprocess
from PIL import Image
import trim
from pypdf import PdfWriter,PdfReader
D=os.path.expanduser('~/w/roughpages25/'); T=open(sys.argv[2]).read(); rows=re.findall(r'^\| (\d\d) \| (.*) \|$',T,re.M); e=html.escape
own=re.search(r"## Lines that are not in Ken's story\n\n(.*?)\n\n##",T,re.S).group(1)
H='<style>@page{size:7in 10in;margin:.55in}body{font:14.5pt/1.42 Helvetica,Arial,sans-serif;color:#111}h1{font-size:30pt;margin:0}h2{font-size:17pt;margin:22px 0 6px}p{margin:0 0 9px}.r{break-inside:avoid;padding:7px 0;border-top:1px solid #ccc}.n{font-weight:700;color:#e23426}ol{margin:2px 0 0;padding-left:26px}</style>'
H+='<h1>Everything Must Go</h1><p>The sixth and last chapter of Volume 4, script and rough pages. 40 pages with the cover.</p><h2>What was added</h2><p>'+e(re.sub(r"Ken's outline",'Your outline',own))+' Any of these can be cut.'+'</p><h2>Script</h2>'
for n,t in rows: H+=f'<div class=r><span class=n>{"Cover" if n=="00" else "Page "+str(int(n))}</span><ol>'+''.join(f'<li>{e(x)}</li>' for x in re.sub(r'^Cover\. ','',t).split(' / '))+'</ol></div>'
os.makedirs('/tmp/pdf',exist_ok=True)
CHROME='/opt/pw-browsers/chromium'
if os.path.exists(CHROME): open('/tmp/pdf/s.html','w').write('<meta charset=utf-8>'+H); subprocess.run([CHROME,'--headless','--no-sandbox','--no-pdf-header-footer','--print-to-pdf=/tmp/pdf/s.pdf','/tmp/pdf/s.html'],check=True,capture_output=True)
else:      # no browser here: the same pages with reportlab
    from reportlab.platypus import SimpleDocTemplate,Paragraph,KeepTogether,HRFlowable,Spacer
    from reportlab.lib.styles import ParagraphStyle as PS
    from reportlab.lib.colors import HexColor as HX
    z=dict(fontName='Helvetica',fontSize=14.5,leading=20.5,textColor=HX('#111111')); B=PS('b',**z,spaceAfter=7); N=PS('n',**{**z,'fontName':'Helvetica-Bold','textColor':HX('#e23426')}); I=PS('i',**z,leftIndent=26,bulletIndent=6); H1=PS('h1',**{**z,'fontName':'Helvetica-Bold','fontSize':30,'leading':36},spaceAfter=6); H2=PS('h2',**{**z,'fontName':'Helvetica-Bold','fontSize':17,'leading':24},spaceBefore=14,spaceAfter=5)
    q=re.findall(r'<(h1|h2|p)>(.*?)</\1>',H,re.S); F=[Paragraph(x,dict(h1=H1,h2=H2,p=B)[k]) for k,x in q]
    for n,t in rows: F.append(KeepTogether([HRFlowable(width='100%',thickness=.7,color=HX('#cccccc'),spaceBefore=5,spaceAfter=5),Paragraph('Cover' if n=='00' else 'Page '+str(int(n)),N)]+[Paragraph(e(x),I,bulletText=f'{i+1}.') for i,x in enumerate(re.sub(r'^Cover\. ','',t).split(' / '))]))
    SimpleDocTemplate('/tmp/pdf/s.pdf',pagesize=(504,720),leftMargin=40,rightMargin=40,topMargin=40,bottomMargin=40).build(F)
N=5; INK,PAPER,RED,BLUE=(9,9,9),(255,255,255),(226,52,38),(24,98,222); mix=lambda a,b:[tuple(round(p+(q-p)*i/N) for p,q in zip(a,b)) for i in range(N+1)]
COL=list(dict.fromkeys(mix(INK,PAPER)+mix(INK,RED)+mix(RED,PAPER)+mix(INK,BLUE)+mix(BLUE,PAPER))); pal=Image.new('P',(1,1)); pal.putpalette([v for q in COL for v in q]+list(PAPER)*(256-len(COL)))
P=[]
for f in sorted(glob.glob(D+'[0-9][0-9].png')):
    im=Image.open(f).convert('RGB').crop([round(v) for v in trim.cut(trim.FIRST['25']+int(f[-6:-4]))]).resize((910,1300),Image.LANCZOS); b=io.BytesIO(); im.quantize(palette=pal,dither=0).save(b,'PNG',optimize=True); P.append(b.getvalue())
open('/tmp/pdf/p.pdf','wb').write(img2pdf.convert(P,layout_fun=img2pdf.get_layout_fun((img2pdf.in_to_pt(7),img2pdf.in_to_pt(10)))))
w=PdfWriter(); [w.append(PdfReader('/tmp/pdf/'+n)) for n in('s.pdf','p.pdf')]; w.add_metadata({'/Title':'Shrimp Detective, chapter 25: Everything Must Go (rough)'}); w.write(sys.argv[1]); print(len(w.pages),'pages',len(P),'drawn',round(os.path.getsize(sys.argv[1])/1e6,1),'MB')
