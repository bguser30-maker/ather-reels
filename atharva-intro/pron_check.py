import subprocess
from pathlib import Path

D = Path(r"C:\Users\MY PC\Documents\edits\ather-reels\atharva-intro\audio\prontest")
for f in sorted(D.glob("*.wav"), key=lambda p: p.name):
    r = subprocess.run(["cactus", "whistle", "playground", str(f), "--language", "en"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    lines = []
    for l in (r.stdout or "").splitlines():
        s = l.strip()
        if not s or s.startswith("whistle") or s.startswith("Warning"):
            continue
        lines.append(s)
    print(f"{f.stem:9s} => {lines[0] if lines else '(none)'}")
