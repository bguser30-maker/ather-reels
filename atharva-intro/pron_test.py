import asyncio, subprocess, sys
from pathlib import Path
import edge_tts

ROOT = Path(r"C:\Users\MY PC\Documents\edits\ather-reels\atharva-intro")
OUT = ROOT / "audio" / "prontest"
OUT.mkdir(parents=True, exist_ok=True)

VARIANTS = {
    "khare_a": "My name is Atharva Khare.",
    "khare_b": "My name is Atharva Kha-ray.",
    "khare_c": "My name is Atharva Kharey.",
    "khare_d": "My name is Atharva Khaaray.",
    "ather_a": "I'll keep making Ather Desk and Ather Code.",
    "ather_b": "I'll keep making Ah-ther Desk and Ah-ther Code.",
    "ather_c": "I'll keep making Aather Desk and Aather Code.",
    "tech_a": "I'm challenging myself to build my own technology.",
    "tech_b": "I'm challenging myself to build my own tech.",
    "jarvis_a": "Ather Desk, Jarvis, and Ather Code.",
}

VOICE = "en-US-AndrewNeural"

async def gen(tag, text):
    mp3 = OUT / f"{tag}.mp3"
    wav = OUT / f"{tag}.wav"
    if wav.exists() and wav.stat().st_size > 8000:
        print("skip", tag)
        return
    for attempt in range(1, 6):
        try:
            com = edge_tts.Communicate(text, VOICE, rate="+4%", boundary="WordBoundary")
            with open(mp3, "wb") as f:
                async for c in com.stream():
                    if c["type"] == "audio":
                        f.write(c["data"])
            subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(mp3),
                            "-ac", "1", "-ar", "16000", str(wav)], check=True)
            print("made", tag)
            return
        except Exception as e:
            print("retry", tag, attempt, type(e).__name__)
            await asyncio.sleep(3)
    print("FAILED", tag)

async def main():
    for tag, text in VARIANTS.items():
        await gen(tag, text)

asyncio.run(main())
