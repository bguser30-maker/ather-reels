# LEDGER — Ather Desk Gemini-style reel (ather-gemini-reel)

Cold-start handover. Read this first; it is the machine-readable state of the job.
Last updated: 2026-12-12 16:40 UTC.

## Task (original goal)
Recreate the Google Gemini 3 launch reel (`/root/jarvis/projects/ref-reel2/DVs45QDD8a1.mp4`,
1916×1080, 30fps, 413 frames = 13.77s) as an "Ather Desk" brand cut — same-to-same pacing and
transition mechanics — rendered to 1280×720 30fps h264, delivered to the owner's phone.

## Current status: v4 DELIVERED (owner said "GREAT WORK")
- Artifact: `/root/jarvis/projects/ather-gemini-reel/renders/ather-desk-gemini.mp4`
  - 8,889,706 B · 13.766667s · 1280×720 · 30fps · h264 + aac 192k
  - md5 `57f1e78e62603af087dc2caa810e4d54` — verified local AND on phone copy (2026-12-12)
- Phone copy: `/storage/emulated/0/MT2/apks/Ather Desk Gemini/ather-desk-gemini.mp4`
  + `poster.jpg` (5.0s chat frame) + `preview-grid.jpg`
- Repo: `bguser30-maker/ather-reels` (main), commit `b72f3e9` — source pushed, `audio/track.wav`
  intentionally NOT pushed (copyright).
- All frames rendered 413/413, mblur windows applied, ffmpeg mux `EXIT=0` (see `logs/render.log`).

## Done (path / proof)
- [x] Reference frame analysis + measured transition catalog → `docs/REEL-METHOD.md`
- [x] v3 dark cut (zoom-through, bloom, pill→doc) → superseded by v4
- [x] v4 white gradient full re-skin (A–F) → `styles.css`, verified via snapshot strips
- [x] AE transition rewrite (speed-through-cut, no dissolves, doc punch-in) → `timeline.js`
- [x] Shutter motion blur post pass → `scripts/mblur.py`, applied 4 windows (112–128, 234–254,
      311–325, 344–362), `MBLUR_EXIT=0`
- [x] Render + mux → 8,889,706 B mp4, md5 both ends verified
- [x] Repo push `b72f3e9` + MEMORY.md entry + `memory-sync.sh`

## In-Flight: none. No background jobs running.

## Next (command-grade)
1. To re-render from current source:
   `cd /root/jarvis/projects/ather-gemini-reel && rm -rf frames && mkdir frames && setsid nohup bash render-gemini.sh >/dev/null 2>&1 < /dev/null & disown`
   then poll `tail -2 logs/render.log` (≈4–5 min, 413 frames @ ~1.9f/s + mblur + mux).
2. To deliver:
   `D="/storage/emulated/0/MT2/apks/Ather Desk Gemini"; cp renders/{ather-desk-gemini.mp4,poster.jpg,preview-grid.jpg} "$D/"; chmod 666 "$D"/*; sync; md5sum renders/ather-desk-gemini.mp4 "$D/ather-desk-gemini.mp4"`
3. To push source: sync project files → `/root/jarvis/push/ather-reels/ather-gemini-reel/`, commit, push.
4. If owner asks for a v5 tweak: probe first with
   `node scripts/snap.mjs "$PWD/index.html" "$PWD/.snapN" 3.96,4.02,8.4,8.5,10.55,11.7` before any full render.

## Immutable decisions (owner directives — do NOT re-litigate)
- **ALL-WHITE gradient background** for every scene (owner, 2026-12-12, answered "all white").
  Palette: bg `#ffffff→#f3f5fa→#e7ebf4` + faint cobalt bloom; ink `#14161d`; cobalt `#2B4EFF`.
- **Ather logo endcard** (sparkle + "Ather Desk" wordmark, typed).
- **AE-style transitions, NO dissolves** — cuts happen while motion is at peak speed; the next shot
  arrives still zooming and settles. Owner: "transitions look Made by AI", "same transitions",
  "document one zooms in".
- **Document punch-zooms IN** on entry (0.62→1.05 expo.out, alpha snaps — never a scale-fade).
- Timing skeleton = reference: 413 frames @30fps; only hard cut = 2.17s (A→B); B→C cut at 3.93;
  C→D at 8.35; D→E at 10.52; E→F at 11.78; end 13.77.
- Deliverable = 1280×720 30fps mp4, md5-verified on phone. Poster = 5.0s chat frame.
- Never push `audio/track.wav` to the public repo.

## Pitfalls (each was a real bug here)
- White flash is INVISIBLE on the white bg — punch comes from the hard cut + soft blue radial bloom;
  do not use a white pillflash, and never a hard rounded rect on white (leaves a gray ghost).
- Zoom speed must peak AT the cut (AE: speed graph peaks on the edit). Static-landing cuts read AI-made.
- Do not fade UI out before a dive — let the zoom carry elements; fades = the "dissolving" look owner hates.
- `transform-origin` changes after the fact re-render earlier frames around the new origin — set once in CSS
  (`.chatzoom{transform-origin:860px 464px}`).
- CSS `filter: blur()` is ~4.1s/frame on this phone — never. Use `scripts/mblur.py` (PIL 3-frame blend).
- mblur windows are 1-based inclusive and blend toward the PAST; keep them tight around cuts.
- snap.mjs needs an ABSOLUTE file URL: `node scripts/snap.mjs "$PWD/index.html" ...`.
- Launch renders detached (`setsid nohup ... & disown`); the tool call may time out but the job runs.
- Phone RAM ≈ 3.7G; chromium one worker only. Frames live in `frames/` (~180M) — delete when done.
- `pkill`/`pgrep` patterns must bracket a letter (`rende[r].mjs`) or they kill their own wrapper.

## Constraints
- 1280×720, 30fps, 413 frames, single paused GSAP timeline `window.__timelines['ather-gemini-reel']`,
  deterministic (`tl.time(t)` seeks). Vendored GSAP in `assets/vendor/gsap.min.js`.
- Sound = `audio/track.wav` (reference music bed) — local only, never in git.
- Owner wants instant delivery when he says "deliver" — do not wait for perfect QC.

## File map
- `index.html` — scenes sA–sF, sparkle SVG gradient defs, chat/doc markup
- `styles.css` — white-gradient skin, chat, pill, doc, endcard, transition parts
- `timeline.js` — full timeline (easing, impacts, cursor, morph chain, mblur window timings)
- `scripts/mblur.py` — post shutter-blur windows
- `scripts/snap.mjs` — puppeteer snapshot tool; `scripts/render.mjs` — frame renderer
- `render-gemini.sh` — render → mblur → mux → renders/ather-desk-gemini.mp4
- `logs/render.log` — last run evidence
- `docs/REEL-METHOD.md` (repo) — method, measured reference catalog, v3/v4 lessons
