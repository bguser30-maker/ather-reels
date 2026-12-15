import asyncio, subprocess
from pathlib import Path
import edge_tts

ROOT = Path(r"C:\Users\MY PC\Documents\edits\ather-reels\atharva-intro")
OUT = ROOT / "audio" / "prontest2"
OUT.mkdir(parents=True, exist_ok=True)
VOICE = "en-US-AndrewNeural"

CASES = {
    "ath_1": "This is Ather.",
    "ath_2": "This is Aathur.",
    "ath_3": "This is Athur.",
    "ath_4": "This is Ah-thur.",
    "ath_5": "This is Aathar.",
    "ath_6": "This is Aa-thur.",
    "kha_1": "My name is Khare.",
    "kha_2": "My name is Kha-ray.",
    "kha_3": "My name is Kharay.",
    "kha_4": "My name is Kha-reh.",
}

async def one(tag, text):
    mp3 = OUT / f"{tag}.mp3"
    for attempt in range(4):
        try:
            com = edge_tts.Communicate(text, VOICE, rate="+4%", boundary="WordBoundary")
            with open(mp3, "wb") as f:
                async for c in com.stream():
                    if c["type"] == "audio":
                        f.write(c["data"])
            break
        except Exception as e:
            print("retry", tag, type(e).__name__)
            await asyncio.sleep(3)
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(mp3),
                    "-ac", "1", "-ar", "16000", str(OUT / f"{tag}.wav")], check=True)

async def main():
    for t, s in CASES.items():
        await one(t, s)
    print("done")

asyncio.run(main())
