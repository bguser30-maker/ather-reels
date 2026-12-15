import json
from pathlib import Path

ROOT = Path(r"C:\Users\MY PC\Documents\edits\ather-reels\atharva-intro")
words = json.load(open(ROOT / "audio" / "vo_main.words.json", encoding="utf-8"))
arr = [[round(w["t"], 3), w["word"]] for w in words]
html = (ROOT / "index.html").read_text(encoding="utf-8")
if "__WORDS__" in html:
    html = html.replace("__WORDS__", json.dumps(arr))
    (ROOT / "index.html").write_text(html, encoding="utf-8")
    print("injected", len(arr), "words")
else:
    print("marker already replaced")
