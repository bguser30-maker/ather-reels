import asyncio,base64,json,os,shutil,socket,subprocess,tempfile,time,urllib.request
from pathlib import Path
import websockets
ROOT=Path(__file__).resolve().parent
CH=[os.environ.get("CHROME"),r"C:\Program Files\Google\Chrome\Application\chrome.exe",r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",shutil.which("chrome")]
def fc():
    for c in CH:
        if c and Path(c).exists(): return c
    raise SystemExit("no chrome")
def fp():
    s=socket.socket();s.bind(("127.0.0.1",0));p=s.getsockname()[1];s.close();return p
OP=urllib.request.build_opener(urllib.request.ProxyHandler({}))
def hj(u,m="GET"):
    r=urllib.request.Request(u,method=m)
    with OP.open(r,timeout=10) as f: return json.loads(f.read().decode())
async def wj(port):
    u=f"http://127.0.0.1:{port}/json/version";e=time.time()+40
    while time.time()<e:
        try:return hj(u)
        except Exception: await asyncio.sleep(.15)
class C:
    def __init__(s,ws):s.ws=ws;s.i=0
    async def snd(s,m,p=None):
        s.i+=1;mid=s.i;await s.ws.send(json.dumps({"id":mid,"method":m,"params":p or {}}))
        while True:
            msg=json.loads(await asyncio.wait_for(s.ws.recv(),timeout=120))
            if msg.get("id")==mid: return msg.get("result",{})
    async def ev(s,e): return await s.snd("Runtime.evaluate",{"expression":e,"returnByValue":True})
JS="""(()=>{
 const p=document.getElementById('phrase');
 const inner=p.querySelector('.inner');
 const cs=getComputedStyle(inner);
 const r=inner.getBoundingClientRect();
 const top=document.getElementById('typed').textContent+'|'+document.getElementById('word').style.display;
 return JSON.stringify({
  color:cs.color,font:cs.fontFamily,size:cs.fontSize,
  rect:[r.x,r.y,r.width,r.height],
  fonts:document.fonts.status,
  satoshi:document.fonts.check('40px Satoshi'),
  topEl:top?top.tagName+'#'+top.id+'.'+top.className:null,
  bg:getComputedStyle(document.getElementById('bgGlow')).background.slice(0,80),
  stageTr:getComputedStyle(document.getElementById('stage')).transform, pv:getComputedStyle(p).visibility, pclip:getComputedStyle(p).clipPath, pfilter:getComputedStyle(p).filter, pcontent:getComputedStyle(p).contentVisibility, pz:getComputedStyle(p).zIndex, ancestors:[p,inner].map(e=>[e.id||e.className,getComputedStyle(e).visibility,getComputedStyle(e).opacity,getComputedStyle(e).filter,getComputedStyle(e).display])
 });
})()"""
async def main():
    port=fp();prof=Path(tempfile.mkdtemp(prefix="dg_"));url=Path(ROOT,"index.html").as_uri()
    log=open(Path(tempfile.gettempdir())/"dg.log","w",encoding="utf-8",errors="replace")
    proc=subprocess.Popen([fc(),f"--remote-debugging-port={port}","--remote-allow-origins=*",f"--user-data-dir={prof}","--headless=new","--no-first-run","--disable-extensions","--force-device-scale-factor=1","--window-size=1080,1080","about:blank"],stdout=log,stderr=log)
    try:
        await wj(port)
        t=hj(f"http://127.0.0.1:{port}/json/new?{url}","PUT")
        async with websockets.connect(t["webSocketDebuggerUrl"],max_size=None,proxy=None) as ws:
            c=C(ws);await c.snd("Page.enable");await c.snd("Runtime.enable")
            await c.snd("Emulation.setDeviceMetricsOverride",{"width":1080,"height":1080,"deviceScaleFactor":1,"mobile":False})
            for _ in range(400):
                r=await c.ev("window.__ready === true")
                if r.get("result",{}).get("value"):break
                await asyncio.sleep(.1)
            for T in [5.6,6.4]:
                await c.ev(f"window.__seek({T});void document.body.offsetHeight;")
                await asyncio.sleep(.35)
                r=await c.ev(JS)
                print(T, json.loads(r.get("result",{}).get("value","{}")))
                shot=await c.snd("Page.captureScreenshot",{"format":"png","fromSurface":True,"captureBeyondViewport":False})
                (ROOT/"probe"/"diag_00050.png").write_bytes(base64.b64decode(shot["data"]))
    finally:
        proc.terminate()
        try:proc.wait(timeout=8)
        except:proc.kill()
        log.close();shutil.rmtree(prof,ignore_errors=True)
asyncio.run(main())


