import asyncio, json, sys, subprocess
from pathlib import Path
import edge_tts

ROOT = Path(r"C:\Users\MY PC\Documents\edits\ather-reels\atharva-intro")
OUT = ROOT / "audio"
OUT.mkdir(exist_ok=True)

TEXT = (
    "Hey, I'm a video editor. "
    "My name is Atharva Kha-ray, and I'm thirteen. "
    "I'm challenging myself to build my own technology. "
    "For the last few years, I've been doing what I enjoy most: editing videos. "
    "Right now, I have no team, no clients behind me. "
    "Just an obsession with building better. "
    "So from today, I'll be sharing everything I build. "
    "I'll keep making Aathur Desk, Jarvis, and Aathur Code. "
    "Keep building and see what happens. "
    "I'll keep going until I land my first users. "
    "I honestly don't know how long it's going to take, "
    "and that's what makes it exciting."
)

VOICE = sys.argv[1] if len(sys.argv) > 1 else "en-US-AndrewNeural"
RATE = sys.argv[2] if len(sys.argv) > 2 else "+4%"
TAG = sys.argv[3] if len(sys.argv) > 3 else "andrew"

async def main():
    mp3 = OUT / f"vo_{TAG}.mp3"
    com = edge_tts.Communicate(TEXT, VOICE, rate=RATE, pitch="+0Hz",
                               boundary="WordBoundary")
    words = []
    with open(mp3, "wb") as f:
        async for chunk in com.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                words.append({
                    "word": chunk["text"],
                    "t": round(chunk["offset"] / 1e7, 3),
                    "d": round(chunk["duration"] / 1e7, 3),
                })
    (OUT / f"vo_{TAG}.words.json").write_text(json.dumps(words, indent=1), encoding="utf-8")
    wav = OUT / f"vo_{TAG}.wav"
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(mp3),
                    "-ac", "2", "-ar", "48000", str(wav)], check=True)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                "-of", "csv=p=0", str(wav)], capture_output=True, text=True).stdout)
    print(f"{VOICE} rate={RATE} duration={dur:.3f}s words={len(words)}")
    print("last word ends at %.3f" % (words[-1]["t"] + words[-1]["d"] if words else 0))

asyncio.run(main())
