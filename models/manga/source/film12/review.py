"""review.py OUT.pdf SCRIPT.md : one light PDF for reading on a phone: the script first, then the rough lettered pages cut to 7 x 10 in"""
import sys,io,re,os,html,glob,img2pdf,subprocess
from PIL import Image
import trim
from pypdf import PdfWriter,PdfReader
D=os.path.expanduser('~/w/roughpages12/'); T=open(sys.argv[2]).read(); rows=re.findall(r'^\| (\d\d) \| (.*) \|$',T,re.M); e=html.escape
own=re.search(r"## Lines that are not in Ken's story\n\n(.*?)\n\n##",T,re.S).group(1)
H='<style>@page{size:7in 10in;margin:.55in}body{font:14.5pt/1.42 Helvetica,Arial,sans-serif;color:#111}h1{font-size:30pt;margin:0}h2{font-size:17pt;margin:22px 0 6px}p{margin:0 0 9px}.r{break-inside:avoid;padding:7px 0;border-top:1px solid #ccc}.n{font-weight:700;color:#e23426}ol{margin:2px 0 0;padding-left:26px}</style>'
H+='<h1>Bench Warrant</h1><p>Chapter 12, script and rough pages. 37 pages with the cover. Other titles: Court Bouillon, or Open and Shut.</p><h2>Not in your story</h2><p>'+e(own.replace('Cut any of them if he does not like them. His own beats start at page 9 and keep his order and his last line.','Any of these can be cut. Your own beats start at page 9 and keep your order and your last line.'))+'</p><h2>Script</h2>'
for n,t in rows: H+=f'<div class=r><span class=n>{"Cover" if n=="00" else "Page "+str(int(n))}</span><ol>'+''.join(f'<li>{e(x)}</li>' for x in re.sub(r'^Cover\. ','',t).split(' / '))+'</ol></div>'
open('/tmp/pdf/s.html','w').write('<meta charset=utf-8>'+H); subprocess.run(['/opt/pw-browsers/chromium','--headless','--no-sandbox','--no-pdf-header-footer','--print-to-pdf=/tmp/pdf/s.pdf','/tmp/pdf/s.html'],check=True,capture_output=True)
N=5; INK,PAPER,RED,BLUE=(9,9,9),(255,255,255),(226,52,38),(24,98,222); mix=lambda a,b:[tuple(round(p+(q-p)*i/N) for p,q in zip(a,b)) for i in range(N+1)]
COL=list(dict.fromkeys(mix(INK,PAPER)+mix(INK,RED)+mix(RED,PAPER)+mix(INK,BLUE)+mix(BLUE,PAPER))); pal=Image.new('P',(1,1)); pal.putpalette([v for q in COL for v in q]+list(PAPER)*(256-len(COL)))
P=[]
for f in sorted(glob.glob(D+'[0-9][0-9].png')):
    im=Image.open(f).convert('RGB').crop([round(v) for v in trim.cut(trim.FIRST['12']+int(f[-6:-4]))]).resize((910,1300),Image.LANCZOS); b=io.BytesIO(); im.quantize(palette=pal,dither=0).save(b,'PNG',optimize=True); P.append(b.getvalue())
open('/tmp/pdf/p.pdf','wb').write(img2pdf.convert(P,layout_fun=img2pdf.get_layout_fun((img2pdf.in_to_pt(7),img2pdf.in_to_pt(10)))))
w=PdfWriter(); [w.append(PdfReader('/tmp/pdf/'+n)) for n in('s.pdf','p.pdf')]; w.add_metadata({'/Title':'Shrimp Detective, chapter 12: Bench Warrant (rough)'}); w.write(sys.argv[1]); print(len(w.pages),'pages',len(P),'drawn',round(os.path.getsize(sys.argv[1])/1e6,1),'MB')
