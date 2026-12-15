import asyncio, base64, json, socket, subprocess, tempfile, time, urllib.request
from pathlib import Path
import websockets

ROOT = Path(r"C:\Users\MY PC\Documents\edits\ather-reels\atharva-intro")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))

def free_port():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); p = s.getsockname()[1]; s.close(); return p

def http_json(url, method="GET"):
    req = urllib.request.Request(url, method=method)
    with OPENER.open(req, timeout=10) as r:
        return json.loads(r.read().decode("utf-8", "replace"))

async def wait_json(port, timeout=40):
    end = time.time() + timeout
    while time.time() < end:
        try: return http_json(f"http://127.0.0.1:{port}/json/version")
        except Exception: await asyncio.sleep(0.15)
    raise SystemExit("devtools down")

class CDP:
    def __init__(self, ws): self.ws = ws; self.id = 0
    async def send(self, method, params=None):
        self.id += 1; mid = self.id
        await self.ws.send(json.dumps({"id": mid, "method": method, "params": params or {}}))
        while True:
            msg = json.loads(await asyncio.wait_for(self.ws.recv(), timeout=60))
            if msg.get("id") == mid:
                if "error" in msg: raise RuntimeError(f"{method}: {msg['error']}")
                return msg.get("result", {})
    async def eval(self, expr):
        return await self.send("Runtime.evaluate", {"expression": expr, "returnByValue": True})

async def main():
    port = free_port(); profile = Path(tempfile.mkdtemp())
    log = open(Path(tempfile.gettempdir()) / "m_chrome.log", "w")
    proc = subprocess.Popen([CHROME, f"--remote-debugging-port={port}", "--remote-allow-origins=*",
        f"--user-data-dir={profile}", "--headless=new", "--no-first-run", "--no-default-browser-check",
        "--hide-scrollbars", "--force-device-scale-factor=1", "--window-size=1080,1200",
        "--disable-extensions", "about:blank"], stdout=log, stderr=log)
    try:
        await wait_json(port)
        page = (ROOT / "index.html").as_uri()
        tg = http_json(f"http://127.0.0.1:{port}/json/new?{page}", method="PUT")
        async with websockets.connect(tg["webSocketDebuggerUrl"], max_size=None, proxy=None) as ws:
            c = CDP(ws)
            await c.send("Page.enable"); await c.send("Runtime.enable")
            await c.send("Emulation.setDeviceMetricsOverride",
                         {"width": 1080, "height": 1200, "deviceScaleFactor": 1, "mobile": False})
            for _ in range(200):
                r = await c.eval("window.__ready === true")
                if r.get("result", {}).get("value"): break
                await asyncio.sleep(0.1)
            for T in (16.6, 27.9, 11.0, 6.0, 21.0, 23.0):
                await c.eval(f"window.__seek({T})")
                await asyncio.sleep(0.15)
                sel = ["#p7a","#p7b","#kill"] if T==16.6 else ["#type5"] if T==6.0 else ["#q6","#cap6"] if T==11.0 else ["#keep9"] if T==21.0 else ["#c9c"] if T==23.0 else ["#f3","#ring12"]
                for s in sel:
                    r = await c.eval("""(()=>{const e=document.querySelector('%s');if(!e)return null;const b=e.getBoundingClientRect();return {x:Math.round(b.x),y:Math.round(b.y),w:Math.round(b.width),h:Math.round(b.height),sh:getComputedStyle(e).boxShadow}})()""" % s)
                    print(T, s, r.get("result", {}).get("value"))
    finally:
        proc.terminate()
        try: proc.wait(timeout=8)
        except Exception: proc.kill()
        log.close()

asyncio.run(main())
