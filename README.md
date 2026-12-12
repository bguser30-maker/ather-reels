# Ather Reels

Two short kinetic reels, built the same way: **one self-contained HTML + CSS + GSAP page**
(1280×720, 60 fps), rendered frame-accurately with headless Chromium → PNG frames → ffmpeg.
No 3D, no template engine, no external runtime.

| Reel | What it is | Accent |
|------|------------|--------|
| `spotify-reel/` | Same-to-same recreation of an 8.9 s Spotify kinetic brand reel (Purity of Motion → artist iris → Global Sound → Global Immersion + track cards → All/Friends/Public → More than just audio → It's an experience → Spotify endcard). | Spotify green `#1DB954` / `#1ED760` |
| `ather-desk-reel/` | The **same reel structure and pacing**, rebuilt for **Ather Desk** with its content and exact brand color. | Ather cobalt `#2B4EFF` |

Both are 8.9 s · 60 fps · 1280×720 · the original reel's audio bed.

## Structure (per reel)
```
index.html        DOM: shared green/cobalt bloom + scenes sA..sG
styles.css        tokens, layout, type, glow
timeline.js       the whole paused GSAP timeline (window.__timelines['<id>'])
render-reel.sh    puppeteer frames 0..533 → ffmpeg → renders/<name>.mp4
scripts/render-reel.mjs
assets/fonts.css  base64 Satoshi / Playfair / GeistMono
assets/vendor/gsap.min.js
audio/track.wav   audio bed
renders/          final mp4
stills/           verified beat stills + preview grid
```

## Render
```bash
cd ather-desk-reel      # or spotify-reel
bash render-reel.sh     # → renders/ather-desk-reel.mp4
```
Fast path used here: dropped `filter: blur()` on the bloom (radial gradients are already soft) —
that alone took the phone render from ~4 s/frame to ~0.6 s/frame.

See `docs/REEL-METHOD.md` for the beat map and the exact technique.
