import json,re,sys
d=json.load(open(sys.argv[1]))
x=json.loads(d[0]['text'])['data']['xml']
def row(m):
    cells=re.findall(r'<cell[^>]*>(.*?)</cell>',m.group(0),re.S)
    cells=[re.sub(r'<[^>]+>','',c).strip() for c in cells]
    return '<paragraph>'+'  ·  '.join(c for c in cells if c)+'</paragraph>'
x=re.sub(r'<row[^>]*>.*?</row>',row,x,flags=re.S)
x=re.sub(r'<paragraph[^>]*heading=.(\d)[^>]*>', lambda m:'\n'+'#'*int(m.group(1))+' ', x)
x=re.sub(r'</paragraph>','\n',x)
x=re.sub(r'<[^>]+>','',x)
x=x.replace('&amp;','&').replace('&lt;','<').replace('&gt;','>').replace('&quot;','"').replace('&apos;',"'")
secs={}; cur=None
for line in x.split('\n'):
    line=line.strip()
    if not line: continue
    if line.startswith('## '): cur=line[3:]; secs[cur]=[]; continue
    if cur: secs[cur].append(line)
json.dump(secs,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
print(list(secs))
