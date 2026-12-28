"""Rebuild wiki/README.md from wiki/wiki.json.

Usage: python3 wiki/build_readme.py wiki/wiki.json > wiki/README.md
"""
import json,sys
def gen(d):
    eps=sorted(d['episodes'],key=lambda e:e['number'])
    ch={c['id']:c for c in d['characters']}; th={t['id']:t for t in d['threads']}
    epn={e['id']:e['number'] for e in d['episodes']}
    o=[f"# Cranberry Hills Wiki\n\nThe official registry of The Wonderful Town of Cranberry Hills: {len(eps)} episodes, {len(ch)} citizens, {len(th)} story threads. Machine-readable copy: [wiki.json](wiki.json).\n\n## Episodes\n"]
    for e in eps:
        s=f"### {e['number']}. [{e['title']}]({e['url']})\n\n{e['summary']}\n"
        if e.get('storyBits'): s+=f"\n*{e['storyBits']}*\n"
        if e['characterIds']: s+="\nCitizens: "+", ".join(ch[i]['name'] for i in e['characterIds'])+"\n"
        if e['threadIds']: s+="\nThreads: "+", ".join(th[i]['title'] for i in e['threadIds'])+"\n"
        if e.get('film') or e.get('mangaChapter'):
            L=[]
            if e.get('film'): L.append(f"Film: [{e['film']}](../models/films/{e['film']}/)")
            if e.get('mangaChapter'): L.append(f"Manga: [chapter {e['mangaChapter']}](../{e['mangaPdf']})")
            s+="\n"+" · ".join(L)+"\n"
        o.append(s)
    o.append("## Citizens\n")
    for c in sorted(ch.values(),key=lambda c:c['name'].lower()):
        s=f"### {c['name']}"+(" (unconfirmed)" if c['status']!='confirmed' else "")+"\n\n"
        if c.get('bio'): s+=c['bio']+"\n\n"
        L=[]
        if c.get('catchphrase'): L.append(f"- Catchphrase: {c['catchphrase']}")
        if c.get('visualNotes'): L.append(f"- Visual: {c['visualNotes']}")
        if c.get('voiceNotes'): L.append(f"- Voice: {c['voiceNotes']}")
        if c['episodeIds']: L.append("- Episodes: "+", ".join(str(x) for x in sorted(epn[i] for i in c['episodeIds'])))
        s+=("\n".join(L)+"\n") if L else ""
        o.append(s)
    o.append("## Story threads\n")
    for t in sorted(th.values(),key=lambda t:t['title'].lower()):
        o.append(f"### {t['title']}\n\n{t['description']}\n\nEpisodes: "+", ".join(str(x) for x in sorted(epn[i] for i in t['episodeIds']))+"\n")
    if d.get('unpublishedFilms'):
        o.append("## Films not on the playlist\n")
        o.append("\n".join(f"- [{f['title']}](../models/films/{f['film']}/): {f['note']}" for f in d['unpublishedFilms'])+"\n")
    if d.get('continuity'):
        o.append("## Continuity desk\n\nWhere the sources disagree. Open items wait on Ken; fixed items say what the wiki now follows.\n")
        for st,head in (('open','Open'),('fixed','Fixed')):
            o.append(f"### {head}\n")
            for c in d['continuity']:
                if c['status']!=st: continue
                s=f"**{c['topic']}.** "+" ".join(f"{a}: {b}." if not b.endswith(('.','?','"')) else f"{a}: {b}" for a,b in c['sources'])+f" Wiki: {c['wiki']}"
                if c.get('question'): s+=f" Question: {c['question']}"
                o.append(s+"\n")
    return "\n".join(o)
if __name__=='__main__':
    d=json.load(open(sys.argv[1])); sys.stdout.write(gen(d))
