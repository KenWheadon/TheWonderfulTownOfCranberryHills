"""Build the wiki website in docs/ from wiki/wiki.json.

Usage: python3 wiki/build_site.py

Writes docs/index.html (wiki/site.html with the wiki data filled in) and
docs/thumbs/<videoId>.jpg, small copies of sources/thumbnails. Run it again
after any change to wiki.json or site.html. Needs Pillow for the thumbnails.
"""
import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
WIKI = ROOT / "wiki" / "wiki.json"
TEMPLATE = ROOT / "wiki" / "site.html"
THUMBS = ROOT / "sources" / "thumbnails"
OUT = ROOT / "docs"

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
            im.thumbnail((320, 240))
            im.save(dest, "JPEG", quality=78, optimize=True)
        ep["thumb"] = f"thumbs/{dest.name}"

    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = TEMPLATE.read_text(encoding="utf-8").replace("/*DATA*/", blob)
    (OUT / "index.html").write_text(html, encoding="utf-8")
    (OUT / ".nojekyll").write_text("")
    print(f"docs/index.html: {len(data['characters'])} citizens, "
          f"{len(data['episodes'])} episodes, {sum('thumb' in e for e in data['episodes'])} thumbnails")


if __name__ == "__main__":
    main()
