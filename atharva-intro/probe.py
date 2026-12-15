import asyncio, base64, json, os, shutil, socket, subprocess, sys, tempfile, time, urllib.request
from pathlib import Path
import websockets

ROOT = Path(__file__).resolve().parent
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
            if msg.get("method") in ("Runtime.exceptionThrown", "Runtime.consoleAPICalled"):
                p = msg["params"]
                if msg["method"] == "Runtime.exceptionThrown":
                    d = p["exceptionDetails"]
                    print("JS ERROR:", d.get("text"), d.get("exception", {}).get("description", "")[:400])
                else:
                    args = " ".join(str(a.get("value", a.get("description", ""))) for a in p.get("args", []))
                    if p.get("type") in ("error", "warning"):
                        print("CONSOLE", p["type"], args[:300])
    async def eval(self, expression):
        return await self.send("Runtime.evaluate", {"expression": expression, "returnByValue": True})

async def main(times):
    chrome = CHROME
    port = free_port(); profile = Path(tempfile.mkdtemp())
    log = open(Path(tempfile.gettempdir()) / "probe_chrome.log", "w")
    proc = subprocess.Popen([chrome, f"--remote-debugging-port={port}", "--remote-allow-origins=*",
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
            err = await c.eval("window.__err || ''")
            if err.get("result", {}).get("value"):
                print("page error:", err["result"]["value"])
            out = ROOT / "qc"
            out.mkdir(exist_ok=True)
            for t in times:
                await c.eval(f"window.__seek({t})")
                await asyncio.sleep(0.18)
                shot = await c.send("Page.captureScreenshot", {"format": "png", "fromSurface": True})
                p = out / f"p_{t:06.2f}.png"
                p.write_bytes(base64.b64decode(shot["data"]))
                print("saved", p.name)
            # metrics
            for sel in ["#nm1", "#nm2", "#type5", "#q6", "#card4", "#keep9"]:
                r = await c.eval(f"""(()=>{{const e=document.querySelector('{sel}');if(!e)return null;const b=e.getBoundingClientRect();return [Math.round(b.x),Math.round(b.y),Math.round(b.width),Math.round(b.height)]}})()""")
                print(sel, r.get("result", {}).get("value"))
    finally:
        proc.terminate()
        try: proc.wait(timeout=8)
        except Exception: proc.kill()
        log.close(); shutil.rmtree(profile, ignore_errors=True)

if __name__ == "__main__":
    ts = [float(x) for x in sys.argv[1:]] or [0.5, 1.5, 2.5, 3.4, 4.8, 6.0, 8.0, 9.5, 11.0, 13.5, 15.2, 16.0, 18.8, 21.5, 24.6, 26.0, 27.9, 29.5, 31.4, 32.4]
    asyncio.run(main(ts))
