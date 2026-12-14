# LEDGER — Ather Desk Commercial (SaaS)

Status: **v2 rendered & verified — WITH AUDIO, camera, frame-flood.** Owner rejected v1
(no SFX/music, no zoom energy, "looks shit"). v2 copies the reference's motion + real bed.
Built 2026-12-14.

Read first: `../docs/ATHER-MOTION-STYLE.md` (M1–M7, the law) and `../docs/REEL-METHOD.md`.

## What it is
A 14.77 s, 1080×1080, 60 fps kinetic SaaS commercial for **Ather Desk** — the AI workforce
that plans, hires and executes. One continuous piece of matter changing state, retimed to the
owner-approved “Pintreset” reference (`DgXYGwOtrsn`, 14.7667 s loop) and carrying its bed.

## Design contract (from the CLIs)
See `DESIGN.md`. Summary: near-black `#0a0d14` / surface `#131824` / ink `#e9edf3` /
**Ather cobalt `#2B4EFF`** / cream `#F3EBDD`; Satoshi + Geist Mono (the product’s real faces);
moments `line-carries-colour` + `counter-rolls`.
- ui-ux-pro-max: AI product → dark neutral + accent; magazine/editorial type; AI-native.
- design-taste `deal.mjs` → hero collage; `start.mjs deal` → palette `blue-black-cornflower`
  (branded to cobalt), type `manrope` (overridden to real product faces); `moments.mjs` →
  line-carries-colour, counter-rolls.

## Beat map (14.77 s / 886 frames)
| t | Beat | Mechanic |
|---|---|---|
| 0.00–0.30 | “Your AI workforce.” kinetic compose | open + camera push |
| 0.30–2.10 | task cards + diamond chips fly onto the arc orbit | build |
| 2.97–3.60 | cards/chips spiral-implode into the cobalt mark | M1 + punch-in |
| 3.42–3.95 | mark → square → caret | M2 convert |
| 3.95–4.35 | pill grows | M2 |
| 4.30–6.50 | caret types “Hire an agent to audit my repo” | M3 |
| 6.50–6.92 | submit + check | M3 |
| 7.10–7.95 | **pill floods the whole frame in cobalt** | M4 |
| 7.95–8.35 | cobalt hold | hold |
| 8.30–9.72 | cream Mission Control on cobalt; line climbs; tokens roll to 360M | moments |
| 9.73 | **hard cut** + impact shake | M5 |
| 9.73–10.35 | radial bloom | M6 |
| 9.78–13.35 | nodes burst onto spokes, rotate, collapse | M6 |
| 13.28–14.77 | dot → “Ather Desk” letter morph + tagline | M7 |
| 14.55–14.77 | loop tail | hold |

## Files
- `index.html` — deterministic `window.__seek(T)` timeline, camera on `#stage`, all motion
  computed per frame.
- `DESIGN.md` — the design contract (+ v2 motion upgrade notes).
- `fastrender.py` — headless CDP frame renderer (1080², 60 fps, 6 workers, ~64 s / 886 frames);
  run `--no-blur` (the paperpit `scripts/mblur.py` is not present in this folder).
- `probe.py` / `evalprobe.py` / `diag.py` — beat screenshots + DOM inspection.
- `splice.py` + `_new_seek.js` — how the v2 seek was swapped in (kept for reference).
- `assets/ref.wav` — the reference one-loop bed (14.7667 s); **git-ignored** (local render only).
- `poster.png` (wordmark), `cover_product.png` (Mission Control moment).
- `out/ather_desk_commercial.mp4` — **v2 master with audio**.

## Verified (v2)
- `ffprobe`: h264 1080×1080, 60/1, **886 frames**, yuv420p, 14.766667 s, 2,383,700 B;
  audio AAC 48 kHz stereo.
- `volumedetect`: mean −17.2 dB, peak 0.0 dB → bed is audible, not silent.
- MD5 `CC6AE38897CDA5F735E4C906D1F14B70`.
- QC contact sheet + frame probe (`qc/`, `probe/`): phrase → cards → implode → caret → typing →
  **cobalt frame flood** → cream panel → cut/bloom → constellation → wordmark, all continuous.
- Fixed: `resize` listener reset seek to 0 (blanked every probe and the opener) → now re-seeks
  `lastT`; slider `mix()` now accepts `rgb()` strings; dim/pump stacking on the cut.

## Open / next
- Optional: swap the reference bed for a licensed track if this is published commercially.
- Optional: motion-blur pass on the implode (3.0–3.6) and cut (9.7) windows.
- Optional: 16:9 and 9:16 cuts, and a phone delivery copy (mp4 + poster + md5).
- PaperPit commercial remains rejected (v3) — not part of this deliverable.

## Rules
- Never resolve a transition as a fade or scene swap. Every beat keeps an anchor and morphs.
- Truth only: “plans, hires and executes”, streams thoughts / tool calls / answers, operates
  Windows apps, 360M tokens free, Unlimited Agents / Full Autonomy (Pro), six themes.
