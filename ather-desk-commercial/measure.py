import asyncio, base64, json, os, shutil, socket, subprocess, tempfile, time, urllib.request
from pathlib import Path
import websockets

ROOT = Path(__file__).resolve().parent
CH = [os.environ.get("CHROME"), r"C:\Program Files\Google\Chrome\Application\chrome.exe",
      r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe", shutil.which("chrome")]

def fc():
    for c in CH:
        if c and Path(c).exists():
            return c
    raise SystemExit("no chrome")

def fp():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); p = s.getsockname()[1]; s.close(); return p

OP = urllib.request.build_opener(urllib.request.ProxyHandler({}))

def hj(u, m="GET"):
    r = urllib.request.Request(u, method=m)
    with OP.open(r, timeout=10) as f:
        return json.loads(f.read().decode())

async def wj(port):
    u = f"http://127.0.0.1:{port}/json/version"; e = time.time() + 40
    while time.time() < e:
        try:
            return hj(u)
        except Exception:
            await asyncio.sleep(.15)

class C:
    def __init__(s, ws):
        s.ws = ws; s.i = 0
    async def snd(s, m, p=None):
        s.i += 1; mid = s.i
        await s.ws.send(json.dumps({"id": mid, "method": m, "params": p or {}}))
        while True:
            msg = json.loads(await asyncio.wait_for(s.ws.recv(), timeout=120))
            if msg.get("id") == mid:
                return msg.get("result", {})
    async def ev(s, e):
        return await s.snd("Runtime.evaluate", {"expression": e, "returnByValue": True})

JS = """(()=>{
window.__seek(%T%);
const R=id=>{const el=document.getElementById(id);if(!el)return null;const r=el.getBoundingClientRect();return [Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height)]};
const q=(sel,prop)=>{const el=document.querySelector(sel);return el?getComputedStyle(el)[prop]:null};
return JSON.stringify({mrow:R('mrow'),cap:R('capText'),typed:R('typed'),bar:R('bar'),chip:R('chip'),
word:R('wordtext'),fdisp:q('#capText','fontFamily'),wordW:R('wordtext')});
})()"""

TIMES = [0.4, 1.6, 2.4, 3.3, 4.4, 5.2, 6.5, 7.6, 8.4, 9.2, 10.8, 12.9, 13.4, 14.2, 14.6]

async def main():
    port = fp(); prof = Path(tempfile.mkdtemp(prefix="ms_")); url = Path(ROOT, "index.html").as_uri()
    log = open(Path(tempfile.gettempdir()) / "ms.log", "w", encoding="utf-8", errors="replace")
    proc = subprocess.Popen([fc(), f"--remote-debugging-port={port}", "--remote-allow-origins=*",
                             f"--user-data-dir={prof}", "--headless=new", "--no-first-run",
                             "--disable-extensions", "--force-device-scale-factor=1",
                             "--window-size=1080,1080", "about:blank"], stdout=log, stderr=log)
    out = ROOT / "probe2"; out.mkdir(exist_ok=True)
    try:
        await wj(port)
        t = hj(f"http://127.0.0.1:{port}/json/new?{url}", "PUT")
        async with websockets.connect(t["webSocketDebuggerUrl"], max_size=None, proxy=None) as ws:
            c = C(ws)
            await c.snd("Page.enable"); await c.snd("Runtime.enable")
            await c.snd("Emulation.setDeviceMetricsOverride", {"width": 1080, "height": 1080, "deviceScaleFactor": 1, "mobile": False})
            for _ in range(400):
                r = await c.ev("window.__ready === true")
                if r.get("result", {}).get("value"):
                    break
                await asyncio.sleep(.1)
            for T in TIMES:
                r = await c.ev(JS.replace("%T%", str(T)))
                print(round(T, 2), r.get("result", {}).get("value"))
                await asyncio.sleep(.2)
                shot = await c.snd("Page.captureScreenshot", {"format": "png", "fromSurface": True, "captureBeyondViewport": False})
                (out / f"p_{int(round(T*100)):04d}.png").write_bytes(base64.b64decode(shot["data"]))
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=8)
        except Exception:
            proc.kill()
        log.close(); shutil.rmtree(prof, ignore_errors=True)

asyncio.run(main())
