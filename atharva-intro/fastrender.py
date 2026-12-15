import argparse
import asyncio
import base64
import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

import websockets

ROOT = Path(__file__).resolve().parent
CHROME_CANDIDATES = [
    os.environ.get("CHROME"),
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    shutil.which("chrome"),
    shutil.which("chrome.exe"),
]


def find_chrome():
    for c in CHROME_CANDIDATES:
        if c and Path(c).exists():
            return c
    raise SystemExit("Chrome not found. Set CHROME env var to chrome.exe")


def free_port():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    p = s.getsockname()[1]
    s.close()
    return p


_OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def http_json(url, method="GET"):
    req = urllib.request.Request(url, method=method)
    with _OPENER.open(req, timeout=10) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


async def wait_json(port, timeout=40):
    url = f"http://127.0.0.1:{port}/json/version"
    end = time.time() + timeout
    while time.time() < end:
        try:
            return http_json(url)
        except Exception:
            await asyncio.sleep(0.15)
    raise SystemExit("Chrome DevTools did not come up")


class CDP:
    def __init__(self, ws):
        self.ws = ws
        self.id = 0

    async def send(self, method, params=None):
        self.id += 1
        mid = self.id
        await self.ws.send(json.dumps({"id": mid, "method": method, "params": params or {}}))
        while True:
            raw = await asyncio.wait_for(self.ws.recv(), timeout=30)
            msg = json.loads(raw)
            if msg.get("id") == mid:
                if "error" in msg:
                    raise RuntimeError(f"{method}: {msg['error']}")
                return msg.get("result", {})

    async def eval(self, expression, await_promise=False):
        return await self.send(
            "Runtime.evaluate",
            {
                "expression": expression,
                "returnByValue": True,
                "awaitPromise": await_promise,
            },
        )


async def new_target(port, url):
    for _ in range(50):
        try:
            return http_json(f"http://127.0.0.1:{port}/json/new?{url}", method="PUT")
        except Exception:
            await asyncio.sleep(0.1)
    raise SystemExit("Could not open target")


async def render_chunk(port, page_url, indices, fps, frames_dir, progress, total, w, h):
    pos = 0
    attempts = 0
    while pos < len(indices):
        try:
            tgt = await new_target(port, page_url)
            async with websockets.connect(tgt["webSocketDebuggerUrl"], max_size=None, proxy=None) as ws:
                cdp = CDP(ws)
                await cdp.send("Page.enable")
                await cdp.send("Runtime.enable")
                await cdp.send(
                    "Emulation.setDeviceMetricsOverride",
                    {"width": w, "height": h, "deviceScaleFactor": 1, "mobile": False},
                )
                end = time.time() + 40
                while time.time() < end:
                    r = await cdp.eval("window.__ready === true")
                    if r.get("result", {}).get("value"):
                        break
                    await asyncio.sleep(0.1)
                else:
                    raise RuntimeError("page never became ready")

                await cdp.eval(f"window.__seek({indices[pos] / fps!r}); void document.body.offsetHeight;")
                await asyncio.sleep(0.12)
                await cdp.send(
                    "Page.captureScreenshot",
                    {"format": "png", "fromSurface": True, "captureBeyondViewport": False},
                )

                while pos < len(indices):
                    i = indices[pos]
                    await cdp.eval(f"window.__seek({i / fps!r}); void document.body.offsetHeight;")
                    await asyncio.sleep(0.045)
                    shot = await cdp.send(
                        "Page.captureScreenshot",
                        {"format": "png", "fromSurface": True, "captureBeyondViewport": False},
                    )
                    (frames_dir / f"frame_{i:04d}.png").write_bytes(base64.b64decode(shot["data"]))
                    pos += 1
                    attempts = 0
                    progress[0] += 1
                    done = progress[0]
                    if done % 20 == 0 or done == total:
                        sys.stdout.write(f"\rframe {done}/{total}")
                        sys.stdout.flush()
        except asyncio.CancelledError:
            raise
        except Exception as e:
            attempts += 1
            nxt = indices[pos] if pos < len(indices) else "end"
            print(f"\n[retry {attempts}] {type(e).__name__} near frame {nxt}")
            await asyncio.sleep(0.5)
            if attempts > 12:
                raise


def build_parser():
    p = argparse.ArgumentParser(description="Fast headless renderer for the Atharva intro composition")
    p.add_argument("--page", default=os.environ.get("PP_PAGE", "index.html"))
    p.add_argument("--fps", type=int, default=60)
    p.add_argument("--frames", type=int, default=1971)
    p.add_argument("--w", type=int, default=1080)
    p.add_argument("--h", type=int, default=1200)
    p.add_argument("--audio", default="assets/mix.wav")
    p.add_argument("--start", type=int, default=0)
    p.add_argument("--count", type=int, default=0, help="render only this many frames (debug)")
    p.add_argument("--workers", type=int, default=5)
    p.add_argument("--out", default="out/atharva_intro.mp4")
    p.add_argument("--no-blur", action="store_true", help="skip mblur.py")
    p.add_argument("--no-audio", action="store_true", help="skip the audio bed")
    p.add_argument("--keep-chrome", action="store_true")
    p.add_argument("--resume", action="store_true", help="keep existing frames and render only missing ones")
    return p


async def amain(args):
    chrome = find_chrome()
    port = free_port()
    profile = Path(tempfile.mkdtemp(prefix="pprender_"))
    page_url = Path(ROOT, args.page).as_uri()

    frames_dir = ROOT / "frames"
    frames_dir.mkdir(exist_ok=True)
    if not args.resume:
        for f in frames_dir.glob("frame_*.png"):
            f.unlink()

    indices = list(range(args.start, args.frames))
    if args.count:
        indices = indices[: args.count]
    if args.resume:
        def _missing(i):
            p = frames_dir / f"frame_{i:04d}.png"
            return not (p.exists() and p.stat().st_size > 0)
        indices = [i for i in indices if _missing(i)]
    total = len(indices)

    log_file = str(Path(tempfile.gettempdir()) / "pprender_chrome.log")
    log = open(log_file, "w", encoding="utf-8", errors="replace")

    flags = [
        chrome,
        f"--remote-debugging-port={port}",
        "--remote-allow-origins=*",
        f"--user-data-dir={profile}",
        "--headless=new",
        "--no-first-run",
        "--no-default-browser-check",
        "--disable-extensions",
        "--hide-scrollbars",
        "--force-device-scale-factor=1",
        "--window-size=" + f"{args.w},{args.h}",
        "--disable-background-timer-throttling",
        "--disable-renderer-backgrounding",
        "--disable-backgrounding-occluded-windows",
        "about:blank",
    ]
    proc = subprocess.Popen(flags, stdout=log, stderr=log)
    started = time.time()
    try:
        try:
            await wait_json(port)
        except SystemExit:
            log.flush()
            print("---- chrome log ----")
            print(Path(log_file).read_text(errors="replace")[-4000:])
            print("--------------------")
            raise
        progress = [0]
        n = max(1, min(args.workers, total))
        chunks = [indices[i::n] for i in range(n)]
        chunks = [c for c in chunks if c]
        if chunks:
            await asyncio.gather(
                *[
                    render_chunk(port, page_url, ch, args.fps, frames_dir, progress, total, args.w, args.h)
                    for ch in chunks
                ]
            )
        sys.stdout.write("\n")
        print(f"frames done in {time.time() - started:.0f}s ({total} frames)")
    finally:
        if not args.keep_chrome:
            proc.terminate()
            try:
                proc.wait(timeout=10)
            except Exception:
                proc.kill()
        log.close()
        shutil.rmtree(profile, ignore_errors=True)

    if not args.no_blur:
        mb = subprocess.run([sys.executable, str(ROOT / "scripts" / "mblur.py")])
        if mb.returncode != 0:
            raise SystemExit(f"mblur failed ({mb.returncode})")
        print("mblur done")

    out = ROOT / args.out
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-y", "-framerate", str(args.fps), "-start_number", str(args.start),
           "-i", str(frames_dir / "frame_%04d.png")]
    if not args.no_audio:
        cmd += ["-i", str(ROOT / args.audio), "-c:a", "aac", "-b:a", "192k"]
    cmd += ["-c:v", "libx264", "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p"]
    if not args.no_audio:
        cmd += ["-shortest"]
    cmd += ["-movflags", "+faststart", str(out)]
    ff = subprocess.run(cmd)
    if ff.returncode != 0:
        raise SystemExit(f"ffmpeg failed ({ff.returncode})")
    print(f"rendered -> {out} in {time.time() - started:.0f}s total")


def main():
    args = build_parser().parse_args()
    asyncio.run(amain(args))


if __name__ == "__main__":
    main()
