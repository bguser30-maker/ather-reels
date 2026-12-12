import puppeteer from '/root/videos/nova-promo/node_modules/puppeteer-core/lib/puppeteer/puppeteer-core.js';
import { mkdir, access } from 'node:fs/promises';
import { constants } from 'node:fs';

const file = '/root/jarvis/projects/ather-gemini-reel/index.html';
const cid = 'ather-gemini-reel';
const outDir = process.argv[2] || '/root/jarvis/projects/ather-gemini-reel/frames';
const start = Number(process.argv[3] || 0);
const end = Number(process.argv[4] || 413);
const fps = 30;
await mkdir(outDir, { recursive: true });

const browser = await puppeteer.launch({
  executablePath: '/usr/bin/chromium',
  headless: 'new',
  args: ['--no-sandbox', '--disable-setuid-sandbox', '--disable-gpu', '--disable-dev-shm-usage',
    '--hide-scrollbars', '--mute-audio', '--js-flags=--max-old-space-size=192',
    '--force-device-scale-factor=1', '--window-size=1280,720']
});
const page = await browser.newPage();
page.on('pageerror', e => console.log('PAGEERROR', e.message));
page.on('console', m => { if (m.type() === 'error') console.log('CONSOLE_ERR', m.text().slice(0, 200)); });
await page.setViewport({ width: 1280, height: 720, deviceScaleFactor: 1 });
await page.goto('file://' + file, { waitUntil: 'load', timeout: 45000 });
await page.evaluate(() => document.fonts.ready);
await new Promise(r => setTimeout(r, 1600));
const ok = await page.evaluate((id) => !!(window.__timelines && window.__timelines[id]), cid);
if (!ok) { console.log('FATAL no timeline'); await browser.close(); process.exit(2); }
console.log('READY', start, '->', end);
const t0 = Date.now();
for (let i = start; i < end; i++) {
  const fn = `${outDir}/f${String(i).padStart(4, '0')}.png`;
  try { await access(fn, constants.F_OK); if (i % 100 === 0) console.log('SKIP', i); continue; } catch {}
  const t = i / fps;
  await page.evaluate((id, time) => { window.__timelines[id].time(time); document.body.getBoundingClientRect(); }, cid, t);
  await new Promise(r => setTimeout(r, 30));
  await page.evaluate((id, time) => { window.__timelines[id].time(time); return true; }, cid, t);
  await page.screenshot({ path: fn, captureBeyondViewport: false, optimizeForSpeed: true });
  if (i % 60 === 0 || i === end - 1) {
    const sec = ((Date.now() - t0) / 1000).toFixed(0);
    console.log('FRAME', i, '/', end - 1, sec + 's');
  }
}
console.log('DONE', ((Date.now() - t0) / 1000).toFixed(1) + 's');
await browser.close();
