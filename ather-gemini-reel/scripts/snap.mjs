import puppeteer from '/root/videos/nova-promo/node_modules/puppeteer-core/lib/puppeteer/puppeteer-core.js';
import { mkdir } from 'node:fs/promises';

const file = process.argv[2] || '/root/jarvis/projects/ather-gemini-reel/index.html';
const out = process.argv[3] || '/root/jarvis/projects/ather-gemini-reel/.snap';
const times = (process.argv[4] || '1.5').split(',').map(Number);
const cid = process.argv[5] || 'ather-gemini-reel';
await mkdir(out, { recursive: true });

const browser = await puppeteer.launch({
  executablePath: '/usr/bin/chromium',
  headless: 'new',
  args: ['--no-sandbox', '--disable-setuid-sandbox', '--disable-gpu', '--disable-dev-shm-usage',
    '--hide-scrollbars', '--mute-audio', '--js-flags=--max-old-space-size=192',
    '--force-device-scale-factor=1', '--window-size=1280,720']
});
const page = await browser.newPage();
page.on('pageerror', e => console.log('PAGEERROR', e.message));
page.on('console', m => { if (m.type() === 'error') console.log('CONSOLE_ERR', m.text().slice(0, 300)); });
await page.setViewport({ width: 1280, height: 720, deviceScaleFactor: 1 });
await page.goto('file://' + file, { waitUntil: 'load', timeout: 45000 });
await page.evaluate(() => document.fonts.ready);
await new Promise(r => setTimeout(r, 1600));
const ok = await page.evaluate((id) => !!(window.__timelines && window.__timelines[id]), cid);
console.log('TIMELINE_READY', ok);
if (!ok) { await browser.close(); process.exit(2); }
for (const t of times) {
  await page.evaluate((id, time) => { window.__timelines[id].time(time); document.body.getBoundingClientRect(); }, cid, t);
  await new Promise(r => setTimeout(r, 70));
  await page.evaluate((id, time) => { window.__timelines[id].time(time); return true; }, cid, t);
  const fn = `${out}/t${String(t).replace('.', '_')}.png`;
  await page.screenshot({ path: fn, optimizeForSpeed: true });
  console.log('SAVED', fn);
}
await browser.close();
