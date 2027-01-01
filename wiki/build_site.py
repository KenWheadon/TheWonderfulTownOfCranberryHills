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


# Shrimp Detective manga / graphic novels: books and cases, for the case
# files window, the noscript page and search engines.
MANGA = {
    "series": "Shrimp Detective",
    "blurb": ("Shrimp Detective is Ken Wheadon's manga and graphic novel series "
              "set in Cranberry Hills. Shrimp solves every crime by shooting "
              "the suspect with a revolver that turns them into spaghetti. "
              "His wife Salandra would like him to stop shooting the groceries."),
    "books": [
        {"volume": 1, "title": "Everything Is a Crime", "cases": [1, 2, 3, 4, 5, 6]},
        {"volume": 2, "title": "There's Been a Complaint", "cases": [7, 8, 9, 10, 11, 12]},
        {"volume": 3, "title": "Volume 3", "cases": [13, 14, 15, 16, 17, 18]},
    ],
    "cases": [
        {"number": 1, "title": "Al Dente", "pdf": "models/manga/al-dente-chapter-1.pdf"},
        {"number": 2, "title": "The Cut", "pdf": "models/manga/the-cut-chapter-2.pdf"},
        {"number": 3, "title": "Finger Food", "pdf": "models/manga/finger-food-chapter-3.pdf"},
        {"number": 4, "title": "Angel Hair", "pdf": "models/manga/angel-hair-chapter-4.pdf"},
        {"number": 5, "title": "Served Cold", "pdf": "models/manga/served-cold-chapter-5.pdf"},
        {"number": 6, "title": "Second Opinion", "pdf": "models/manga/second-opinion-chapter-6.pdf"},
        {"number": 7, "title": "Noise Complaint", "pdf": "models/manga/noise-complaint-chapter-7.pdf"},
        {"number": 8, "title": "Root Cause", "pdf": "models/manga/root-cause-chapter-8.pdf"},
        {"number": 9, "title": "Market Price", "pdf": "models/manga/market-price-chapter-9-rough.pdf"},
        {"number": 10, "title": "Crime of Fashion", "pdf": "models/manga/crime-of-fashion-chapter-10-rough.pdf"},
        {"number": 11, "title": "Joy Ride", "pdf": "models/manga/joy-ride-chapter-11-rough.pdf"},
        {"number": 12, "title": "Bench Warrant", "pdf": "models/manga/bench-warrant-chapter-12-rough.pdf"},
        {"number": 13, "title": "Smoking Gun", "pdf": "models/manga/smoking-gun-chapter-13-rough.pdf"},
        {"number": 14, "title": "Shell Game", "pdf": "models/manga/shell-game-chapter-14-rough.pdf"},
        {"number": 15, "title": "Tunnel Vision", "pdf": "models/manga/tunnel-vision-chapter-15-rough.pdf"},
        {"number": 16, "title": "Cleaning House", "pdf": "models/manga/cleaning-house-chapter-16-rough.pdf"},
        {"number": 17, "title": "Shelf Life", "pdf": "models/manga/shelf-life-chapter-17-rough.pdf"},
        {"number": 18, "title": "House Arrest", "pdf": "models/manga/house-arrest-chapter-18-rough.pdf"},
    ],
}

# Character sheets (models/manga/CHARACTER-SHEETS.md): the Volume 3 cast's
# sheets, shown in each citizen's file on the site. Production notes are
# stripped for the public version: no code references, no staging orders.
SHEETS = ROOT / "models" / "manga" / "CHARACTER-SHEETS.md"
SHEET_IDS = {
    "Shrimp Detective": [3], "Salandra": [56], "Mr. Finley": [2],
    "Dry Eye Eel": [6], "Lime": [95], "Rock Salt": [96], "Dart": [97],
    "Boss frog": [98], "Cyclops (pastrami)": [28],
    "Moray Eel, the Chief": [44], "Mr. Finley's kid": [105],
    "Crab family (chapter 13)": [104],
    "Store manager (Extreme Big Market)": [99],
    "Beans woman (Bean Can Woman)": [26], "Unicorn": [39],
    "Ticket inspector": [101], "Deb, corner-store cashier": [102],
    "Burglars": [103], "Police officers": [40],
}
SHEET_LABELS = {"Role": "Role", "Model / look": "Look",
                "Identifiers": "Identifiers", "Signature props": "Props",
                "Expression range": "Expression", "Voice": "Voice",
                "Relationships": "Relationships"}


def sheet_clean(text):
    """Public version of a sheet bullet: no code, no internal orders."""
    import re
    text = re.sub(r"`[^`]*`", "", text)
    text = re.sub(r"\((?:manga|avatar|second-opinion|business-meh|"
                  r"mane-street|noise-complaint|please-hold|root-cause|"
                  r"farty-boys)[^)]*\)", "", text)
    text = re.sub(r"\bCode:\s*[^.]*\.", "", text)
    text = re.sub(r"\bManga mesh[^.]*\.", "", text)
    text = re.sub(r"\bModel reference:[^.]*\.", "", text)
    text = text.replace("**unverified**", "(unconfirmed)")
    text = text.replace("unverified", "unconfirmed")
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    text = re.sub(r"\*([^*]+)\*", r"\1", text)
    text = re.sub(r",? attached to the model,? consistent every panel", "", text)
    text = re.sub(r"\( also holds", "(they also hold", text)
    text = re.sub(r" Name/model (?:\*\*)?unverified.*$", "", text)
    text = text.rstrip(" -")
    # drop production-order sentences and code remnants
    keep = []
    for sent in re.split(r"(?<=\.) ", text):
        low = sent.lower()
        if any(w in low for w in ("codes:", "identifiers via", "attached to the model",
                                  "propagate to", "do not explain", "keep consistent",
                                  "model reference", "in the tree", "mesh", "follow the model")):
            continue
        keep.append(sent)
    text = " ".join(keep)
    text = re.sub(r"\([^)]*[,;]\s*\)", "", text)
    text = re.sub(r"\(\s*[,;][^)]*\)", "", text)
    text = re.sub(r"\s+([,.;:])", r"\1", text)
    text = re.sub(r"\(\s*\)", "", text)
    text = re.sub(r"\s{2,}", " ", text).strip(" ;")
    return text


def character_sheets():
    """{citizen id: [{k, v}, ...]} parsed from CHARACTER-SHEETS.md."""
    import re
    if not SHEETS.exists():
        return {}
    sections, cur = {}, None
    for line in SHEETS.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^#{2,3} (.+)$", line)
        if m:
            cur = m.group(1).strip()
            sections[cur] = []
        elif cur:
            sections[cur].append(line)
    out = {}

    def bullets(lines):
        items, cur = [], None
        for line in lines:
            m = re.match(r"^- \*\*([^*]+):\*\* (.*)$", line)
            if m:
                cur = [m.group(1).strip(), m.group(2)]
                items.append(cur)
            elif cur and line.startswith("  ") and line.strip():
                cur[1] += " " + line.strip()
            elif line.strip() == "---":
                cur = None
        return [(SHEET_LABELS[k], sheet_clean(v)) for k, v in items
                if k in SHEET_LABELS and sheet_clean(v)]

    for heading, ids in SHEET_IDS.items():
        rows = bullets(sections.get(heading, []))
        for cid in ids:
            out.setdefault(cid, []).extend(
                {"k": k, "v": v} for k, v in rows)
    # group rules ride along on each frog's sheet
    group = bullets(sections.get("The Yakuza Frogs (group rules)", []))
    role = [r for r in group if r[0] == "Role"]
    for cid in (95, 96, 97, 98):
        if cid in out and role:
            out[cid].insert(0, {"k": "The Yakuza Frogs", "v": role[0][1]})
    # cart-return guy: first bullet of the two-people section
    cart = bullets(sections.get("Cart-return guy and the cart man", []))
    # that section's bullets are not labelled; parse it directly
    raw = " ".join(l.strip() for l in
                   sections.get("Cart-return guy and the cart man", []))
    m = re.search(r"\*\*Cart-return guy:\*\* (.*?)(?=\*\*The cart man)", raw)
    if m:
        out[100] = [{"k": "Role", "v": sheet_clean(m.group(1))}]
    # five passengers: Pig Man and Cheeto Clown get their lineup entries
    raw = " ".join(l.strip() for l in
                   sections.get("The five passengers (Tunnel Vision)", []))
    for cid, pat in [(7, r"\*\*Pig\*\* — (.*?)(?=\d\. \*\*)"),
                     (12, r"\*\*Cheeto Clown\*\* — (.*?)$")]:
        m = re.search(pat, raw)
        if m:
            out[cid] = [{"k": "Role",
                         "v": "One of the five passengers in Tunnel Vision. "
                              + sheet_clean(m.group(1))}]
    return {cid: rows for cid, rows in out.items() if rows}


def main():
    data = json.loads(WIKI.read_text(encoding="utf-8"))
    data["manga"] = MANGA
    (OUT / "thumbs").mkdir(parents=True, exist_ok=True)
    by_video = {p.stem.split("-", 1)[1]: p for p in THUMBS.glob("*.jpg") if "-" in p.stem}

    for kind, fields in KEEP.items():
        data[kind] = [{k: item[k] for k in fields if k in item} for item in data[kind]]

    sheets = character_sheets()
    for c in data["characters"]:
        if c["id"] in sheets:
            c["sheet"] = sheets[c["id"]]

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
    desc = ("Episode guide, citizen registry and Shrimp Detective manga case "
            "files for The Wonderful Town of Cranberry Hills, Ken Wheadon's "
            "absurd 3D-animated YouTube Shorts series and graphic novels. "
            "Shrimp Detective, Salandra, Sushi Man, Mr. Finley and 100+ residents.")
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
            {"@type": "BookSeries", "name": "Shrimp Detective",
             "description": MANGA["blurb"], "url": site + "#shrimp-detective",
             "author": {"@type": "Person", "name": "Ken Wheadon"},
             "genre": ["Manga", "Graphic novel", "Comedy", "Detective fiction"],
             "hasPart": [{"@type": "Book", "position": b["volume"],
                          "name": f"Shrimp Detective Volume {b['volume']}: {b['title']}",
                          "author": {"@type": "Person", "name": "Ken Wheadon"},
                          "isPartOf": {"@type": "BookSeries", "name": "Shrimp Detective"}}
                         for b in MANGA["books"]]},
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
    repo = "https://github.com/KenWheadon/TheWonderfulTownOfCranberryHills/blob/main/"
    noscript.append("</ol><h2 id=\"shrimp-detective\">Shrimp Detective manga</h2><p>" +
                    esc(MANGA["blurb"]) + "</p>")
    for b in MANGA["books"]:
        noscript.append(f"<h3>Shrimp Detective Volume {b['volume']}: {esc(b['title'])}</h3><ol>")
        noscript += [f'<li>Case {c["number"]}: <a href="{repo}{esc(c["pdf"], quote=True)}">'
                     f'{esc(c["title"])}</a></li>'
                     for c in MANGA["cases"] if c["number"] in b["cases"]]
        noscript.append("</ol>")
    sheeted = [c for c in data["characters"] if c.get("sheet")]
    noscript.append('<h2 id="character-sheets">Character sheets</h2><p>'
                    "Character sheets for the Shrimp Detective manga cast "
                    "and Cranberry Hills residents: role, look, identifiers, "
                    "props, expression, voice and relationships.</p>")
    for c in sorted(sheeted, key=lambda c: c["name"]):
        noscript.append(f"<h3>{esc(c['name'])} — character sheet</h3><dl>")
        noscript += [f"<dt>{esc(r['k'])}</dt><dd>{esc(r['v'])}</dd>"
                     for r in c["sheet"]]
        noscript.append("</dl>")
    noscript.append("<h2>Citizens</h2><p>" +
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
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"<url><loc>{site}</loc></url>\n"
        f"<url><loc>{site}#shrimp-detective</loc></url>\n"
        f"<url><loc>{site}#character-sheets</loc></url>\n"
        "</urlset>\n", encoding="utf-8")
    (OUT / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {site}sitemap.xml\n", encoding="utf-8")
    print(f"docs/index.html: {len(data['characters'])} citizens, "
          f"{len(data['episodes'])} episodes, {sum('thumb' in e for e in data['episodes'])} thumbnails, "
          f"{sum('pic' in c for c in data['characters'])} portraits, "
          f"{len(data['places'])} places, {len(data['radio'])} radio stations, "
          f"{sum('sheet' in c for c in data['characters'])} character sheets")


if __name__ == "__main__":
    main()
