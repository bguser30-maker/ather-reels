# Reel method — how the Spotify reference was decoded and matched

## 1. Decode the reference
- `yt-dlp` the reel → `ffprobe` → **8.9 s · 1916×1078 · 60 fps · VP9 + AAC**.
- Extract frames at 2 fps and 4 fps, tile into contact sheets, then pull **full-res key frames** at
  each beat to read exact copy/layout.
- Rebuild at **1280×720 / 60 fps / 8.9 s** (534 frames) — same aspect, same cadence.

## 2. Beat map (shared by both reels)
| # | Time | Spotify reel | Ather Desk reel | Ground |
|---|------|--------------|-----------------|--------|
| A | 0.00–1.15 | logo + "Purity of Motion" | mark + "From idea to shipped." | bloom |
| B | 1.15–2.05 | artist iris (Diamant Noir) | project iris ("Landing page") | bloom |
| C | 2.05–3.05 | "Global Sound" + 3 artist orbs | "Your workspace" + Project/Context/Skills orbs | bloom |
| D | 3.05–4.45 | "Global Immersion" + paragraph + "Go beyond" + 3 track cards | "One window, no handoff." + copy + "Open workspace" + PLAN/BUILD/SHIP cards | bloom |
| E | 4.45–5.75 | All / Friends / Public → "More than just audio" | All / Threads / Skills → "More than tabs." | bloom |
| F | 5.75–6.95 | "It's an experience" | "It's a workspace." | bloom |
| G | 6.95–8.90 | Spotify logo + wordmark | Ather mark + "Ather Desk" | bloom |

## 3. Technique
- **One paused GSAP timeline**, `window.__timelines['<id>']`; renderer seeks `tl.time(t)` per frame → deterministic.
- **Shared animated bloom** behind everything (`#bg` blobs drifting slowly) keeps continuous motion.
- **Fast transitions** (0.26–0.5 s): each scene scales up and fades while the next is already there —
  snappy, never a boxed slide-in. Text/avatars/cards enter on short `fromTo` staggers.
- **Caret** green/cobalt bar on the accent word for the "typing brand" feel.
- **Brand discipline:** the Ather variant uses the exact Ather token `#2B4EFF` for every accent, glow,
  chip and mark; Spotify variant uses `#1DB954` / `#1ED760`.

## 4. Render (this phone)
- puppeteer-core + `/usr/bin/chromium`, one worker, `--disable-gpu --max-old-space-size=192`.
- 534 frames @ ~0.6 s → ~5 min, then `ffmpeg -framerate 60 … -c:v libx264 -crf 18 -preset ultrafast`.
- **Remove `filter: blur()`** from the bloom — software GL blur is ~7× slower and the radial gradients
  are already soft. This was the single biggest speed win.
- Verify with `ffprobe` (h264 1280×720 60fps + aac) and md5 both ends before delivery.

## 5. Lessons
- `filter: blur(90px)` on large blended elements is a render killer on this device (~4 s/frame).
- Same rhythm + same layout with a different palette + copy reads as "the same style" instantly —
  brand color must be the exact token, not an approximation.
- 60 fps doubles frame count vs 30; confirm the reel is actually 60 before committing to it.
