import asyncio, base64, json, os, shutil, socket, subprocess, sys, tempfile, time, urllib.request
from pathlib import Path
import websockets

ROOT=Path(__file__).resolve().parent
CHROME=[os.environ.get("CHROME"),r"C:\Program Files\Google\Chrome\Application\chrome.exe",r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",shutil.which("chrome")]
def find_chrome():
    for c in CHROME:
        if c and Path(c).exists(): return c
    raise SystemExit("no chrome")
def free_port():
    s=socket.socket(); s.bind(("127.0.0.1",0)); p=s.getsockname()[1]; s.close(); return p
OP=urllib.request.build_opener(urllib.request.ProxyHandler({}))
def hj(url,method="GET"):
    r=urllib.request.Request(url,method=method)
    with OP.open(r,timeout=10) as f: return json.loads(f.read().decode())
async def waitj(port):
    url=f"http://127.0.0.1:{port}/json/version"; end=time.time()+40
    while time.time()<end:
        try: return hj(url)
        except Exception: await asyncio.sleep(.15)
    raise SystemExit("no devtools")
class CDP:
    def __init__(s,ws): s.ws=ws; s.id=0
    async def send(s,m,p=None):
        s.id+=1; mid=s.id
        await s.ws.send(json.dumps({"id":mid,"method":m,"params":p or {}}))
        while True:
            msg=json.loads(await asyncio.wait_for(s.ws.recv(),timeout=180))
            if msg.get("id")==mid:
                if "error" in msg: raise RuntimeError(f"{m}:{msg['error']}")
                return msg.get("result",{})
    async def ev(s,e): return await s.send("Runtime.evaluate",{"expression":e,"returnByValue":True})

async def main():
    times=[0.4,1.1,1.8,2.4,3.1,3.7,4.2,4.8,5.6,6.4,7.6,8.2,8.5,9.1,9.6,10.5,11.6,12.4,13.2,13.9,14.6,12.9,13.05,13.15]
    fps=60
    chrome=find_chrome(); port=free_port(); prof=Path(tempfile.mkdtemp(prefix="probe_"))
    url=Path(ROOT,"index.html").as_uri()
    outdir=ROOT/"probe"; outdir.mkdir(exist_ok=True)
    log=open(Path(tempfile.gettempdir())/"probe_chrome.log","w",encoding="utf-8",errors="replace")
    flags=[chrome,f"--remote-debugging-port={port}","--remote-allow-origins=*",f"--user-data-dir={prof}","--headless=new","--no-first-run","--no-default-browser-check","--disable-extensions","--hide-scrollbars","--force-device-scale-factor=1","--window-size=1080,1080","--disable-background-timer-throttling","--disable-renderer-backgrounding","--disable-backgrounding-occluded-windows","about:blank"]
    proc=subprocess.Popen(flags,stdout=log,stderr=log)
    try:
        await waitj(port)
        tgt=hj(f"http://127.0.0.1:{port}/json/new?{url}",method="PUT")
        async with websockets.connect(tgt["webSocketDebuggerUrl"],max_size=None,proxy=None) as ws:
            c=CDP(ws)
            await c.send("Page.enable"); await c.send("Runtime.enable")
            await c.send("Emulation.setDeviceMetricsOverride",{"width":1080,"height":1080,"deviceScaleFactor":1,"mobile":False})
            end=time.time()+40
            while time.time()<end:
                r=await c.ev("window.__ready === true")
                if r.get("result",{}).get("value"): break
                await asyncio.sleep(.1)
            for t in times:
                await c.ev(f"window.__seek({t}); void document.body.offsetHeight;")
                await asyncio.sleep(.12)
                shot=await c.send("Page.captureScreenshot",{"format":"png","fromSurface":True,"captureBeyondViewport":False})
                (outdir/f"probe_{int(t*100):05d}.png").write_bytes(base64.b64decode(shot["data"]))
                print(f"probe {t}s")
    finally:
        proc.terminate()
        try: proc.wait(timeout=10)
        except Exception: proc.kill()
        log.close(); shutil.rmtree(prof,ignore_errors=True)

asyncio.run(main())


