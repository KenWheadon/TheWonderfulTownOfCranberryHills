"""Build the wiki website in docs/ from wiki/wiki.json.

Usage: python3 wiki/build_site.py

Writes docs/index.html (wiki/site.html with the wiki data filled in) and
docs/thumbs/<videoId>.jpg, small copies of sources/thumbnails, and copies
wiki/art (rendered portraits and cameo sprites, see wiki/render/README.md)
to docs/art. Run it again after any change to wiki.json, site.html or the art.
Needs Pillow for the thumbnails.
"""
import html as html_lib
import json
import shutil
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
WIKI = ROOT / "wiki" / "wiki.json"
TEMPLATE = ROOT / "wiki" / "site.html"
THUMBS = ROOT / "sources" / "thumbnails"
OUT = ROOT / "docs"
ART = ROOT / "wiki" / "art"
SETS = ROOT / "models" / "SETS-AND-PROPS.md"


def table(md, heading):
    """Rows of the first markdown table under a '## heading' line, as lists of cells."""
    rows, on = [], False
    for line in md.splitlines():
        if line.startswith("## "):
            on = line[3:].strip() == heading
            continue
        if on and line.startswith("|") and not line.startswith("|---"):
            rows.append([c.strip().strip("`") for c in line.strip("|").split("|")])
    return rows[1:]

KEEP = {
    "characters": ["id", "name", "status", "bio", "catchphrase", "personality",
                   "visualNotes", "voiceNotes", "socialHandle", "episodeIds"],
    "episodes": ["id", "number", "title", "summary", "storyBits", "characterIds",
                 "threadIds", "url", "videoId", "film", "mangaChapter", "mangaPdf"],
}


def main():
    data = json.loads(WIKI.read_text(encoding="utf-8"))
    (OUT / "thumbs").mkdir(parents=True, exist_ok=True)
    by_video = {p.stem.split("-", 1)[1]: p for p in THUMBS.glob("*.jpg") if "-" in p.stem}

    for kind, fields in KEEP.items():
        data[kind] = [{k: item[k] for k in fields if k in item} for item in data[kind]]

    for ep in data["episodes"]:
        src = by_video.get(ep["videoId"])
        if not src:
            continue
        dest = OUT / "thumbs" / f"{ep['videoId']}.jpg"
        with Image.open(src) as im:
            im = im.convert("RGB")
            w, h = im.size
            if h / w > 0.7:  # 4:3 YouTube frame: crop the black bars to 16:9
                h2 = round(w * 9 / 16)
                top = (h - h2) // 2
                im = im.crop((0, top, w, top + h2))
            im.thumbnail((320, 180))
            im.save(dest, "JPEG", quality=78, optimize=True)
        ep["thumb"] = f"thumbs/{dest.name}"

    # portraits: a render where one exists, otherwise a still from the first episode
    if (OUT / "art").exists():
        shutil.rmtree(OUT / "art")
    shutil.copytree(ART, OUT / "art", ignore=shutil.ignore_patterns("*.json"))
    heights = json.loads((ART / "heights.json").read_text())
    eps = {e["id"]: e for e in data["episodes"]}
    for c in data["characters"]:
        if (ART / "people" / f"{c['id']}.webp").exists():
            c["pic"] = f"art/people/{c['id']}.webp"
            c["h"] = heights.get(str(c["id"]))
        else:
            first = sorted((eps[i] for i in c["episodeIds"] if i in eps and "thumb" in eps[i]), key=lambda e: e["number"])
            if first:
                c["still"] = first[0]["thumb"]

    # places and the town radio, from the sets list and the films' own music
    md = SETS.read_text(encoding="utf-8")
    by_film = {}
    for e in sorted(data["episodes"], key=lambda e: e["number"]):
        by_film.setdefault(e.get("film"), e)
    data["places"] = []
    for place, _code, film in table(md, "Places"):
        e = by_film.get(film)
        if e:
            data["places"].append({"place": place, "ep": e["id"]})
    styles = {"rug-pull": "Tuba and pizzicato", "rug-pull-3": "Tuba and pizzicato",
              "portable": "Game chip music", "well-well-well": "Piano, ukulele and glockenspiel"}
    for style, films in table(md, "Music, played by code"):
        for f in films.split(","):
            styles[f.strip()] = style
    data["radio"] = [{"src": f"art/radio/{p.name}", "ep": by_film[p.stem]["id"],
                      "style": styles.get(p.stem, "Film score")}
                     for p in sorted((ART / "radio").glob("*.mp3"), key=lambda p: by_film.get(p.stem, {}).get("number", 999))
                     if p.stem in by_film]

    # share image for Open Graph / Twitter cards: Mr. Finley on fire (ep. 52)
    share_src = by_video.get("OH3zopq9CrE")
    if share_src:
        with Image.open(share_src) as im:
            im.convert("RGB").resize((1200, 675)).save(
                OUT / "share.jpg", "JPEG", quality=85, optimize=True)

    site = "https://kenwheadon.github.io/TheWonderfulTownOfCranberryHills/docs/"
    desc = ("Episode guide and citizen registry for The Wonderful Town of "
            "Cranberry Hills, Ken Wheadon's absurd 3D-animated YouTube Shorts "
            "series. Shrimp Detective, Sushi Man, Mr. Finley and 80+ more residents.")
    jsonld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebSite", "name": "The Wonderful Town of Cranberry Hills — Wiki",
             "url": site, "description": desc,
             "author": {"@type": "Person", "name": "Ken Wheadon"}},
            {"@type": "TVSeries", "name": "The Wonderful Town of Cranberry Hills",
             "description": desc, "url": site, "image": site + "share.jpg",
             "author": {"@type": "Person", "name": "Ken Wheadon"},
             "numberOfEpisodes": len(data["episodes"]),
             "sameAs": ["https://youtube.com/playlist?list=PLNmQumVO6xuE",
                        "https://github.com/KenWheadon/TheWonderfulTownOfCranberryHills"]},
        ],
    }
    esc = html_lib.escape
    eps = sorted(data["episodes"], key=lambda e: e["number"])
    noscript = ["<noscript><main>",
                "<h1>The Wonderful Town of Cranberry Hills</h1>",
                f"<p>{esc(desc)} {len(eps)} episodes, {len(data['characters'])} "
                f"citizens, {len(data['threads'])} story threads. Watch on "
                '<a href="https://youtube.com/playlist?list=PLNmQumVO6xuE">YouTube</a>.</p>',
                "<h2>Episodes</h2><ol>"]
    noscript += [f'<li><a href="{esc(e["url"], quote=True)}">'
                 f'{e["number"]}. {esc(e["title"])}</a> — {esc(e.get("summary", "")[:200])}</li>'
                 for e in eps]
    noscript.append("</ol><h2>Citizens</h2><p>" +
                    ", ".join(esc(c["name"]) for c in
                              sorted(data["characters"], key=lambda c: c["name"])) +
                    "</p></main></noscript>")

    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = (TEMPLATE.read_text(encoding="utf-8").replace("/*DATA*/", blob)
            .replace("<!--JSONLD-->",
                     '<script type="application/ld+json">' +
                     json.dumps(jsonld, ensure_ascii=False) + "</script>")
            .replace("<!--NOSCRIPT-->", "\n".join(noscript)))
    (OUT / "index.html").write_text(html, encoding="utf-8")
    (OUT / ".nojekyll").write_text("")
    print(f"docs/index.html: {len(data['characters'])} citizens, "
          f"{len(data['episodes'])} episodes, {sum('thumb' in e for e in data['episodes'])} thumbnails, "
          f"{sum('pic' in c for c in data['characters'])} portraits, "
          f"{len(data['places'])} places, {len(data['radio'])} radio stations")


if __name__ == "__main__":
    main()
