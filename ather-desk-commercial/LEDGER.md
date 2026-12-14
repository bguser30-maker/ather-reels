# LEDGER — Ather Desk Commercial (SaaS)

Status: **v1 rendered & verified.** Silent master. Built 2026-12-14.

Read first: `../docs/ATHER-MOTION-STYLE.md` (M1–M7, the law) and `../docs/REEL-METHOD.md`.

## What it is
A 16.5 s, 1080×1080, 60 fps kinetic SaaS commercial for **Ather Desk** — the AI workforce
that plans, hires and executes. One continuous piece of matter changing state, following the
owner-approved “Pintreset” reference grammar (never a slideshow).

## Design contract (from the CLIs)
See `DESIGN.md`. Summary: near-black `#0a0d14` / surface `#131824` / ink `#e9edf3` /
**Ather cobalt `#2B4EFF`** / cream `#F3EBDD`; Satoshi + Geist Mono (the product’s real faces);
moments `line-carries-colour` + `counter-rolls`.
- ui-ux-pro-max: AI product → dark neutral + accent; magazine/editorial type; AI-native.
- design-taste `deal.mjs` → hero collage; `start.mjs deal` → palette `blue-black-cornflower`
  (branded to cobalt), type `manrope` (overridden to real product faces); `moments.mjs` →
  line-carries-colour, counter-rolls.

## Beat map (16.5 s)
| t | Beat | Mechanic |
|---|---|---|
| 0.00–0.40 | “Your AI workforce.” composes | open |
| 0.40–2.50 | glowing task cards fly onto an arc orbit | build |
| 2.50–3.25 | cards spiral-implode into cobalt mark | M1 |
| 3.25–4.00 | mark → square → caret → search pill | M2 |
| 3.95–6.30 | caret types “Hire an agent to audit my repo”, submits | M3 |
| 6.30–7.00 | bg dims to black, pill floods cobalt | M4 |
| 7.00–8.60 | cream Mission Control; cobalt line climbs, rows reveal; tokens roll to 360M | moments |
| 8.70–9.05 | panel recedes to black; hard cut | M5 |
| 9.15–12.15 | cards burst onto spokes, rotate, collapse | M6 |
| 12.15–15.40 | dot → “Ather Desk” letter morph + tagline | M7 |
| 15.40–16.50 | wordmark breathes, loops | hold |

## Files
- `index.html` — deterministic `window.__seek(T)` timeline (all motion computed per frame).
- `DESIGN.md` — the design contract.
- `fastrender.py` — headless CDP frame renderer (1080², 60 fps, 6 workers, ~65 s / 990 frames).
- `probe.py` / `evalprobe.py` — beat + DOM inspection.
- `poster.png` (wordmark), `cover_product.png` (Mission Control moment).
- `out/ather_desk_commercial.mp4` — **silent master**, 1080×1080, 60 fps, 16.5 s,
  MD5 `6988A9FCB97B2411ECB987E6A95FD4A6`.

## Verified
- `ffprobe`: h264, 1080×1080, 60/1, 990 frames, yuv420p, 16.50 s, 1,648,321 B.
- MD5 `6988A9FCB97B2411ECB987E6A95FD4A6`.
- QC contact sheet (`qc/contact.png`): phrase → cards → implode → caret/field → typing →
  Mission Control → bloom → constellation → wordmark, all continuous.

## Open / next
- **Audio:** none yet (silent master). Add a licensed bed + UI ticks, then re-mux (no re-render).
- Optional motion-blur pass on the M1 implode and M5→M6 cut windows.
- Longer 16:9 variant and a 9:16 story cut if the owner wants it.

## Rules
- Never resolve a transition as a fade or scene swap. Every beat keeps an anchor and morphs.
- Truth only: “plans, hires and executes”, streams thoughts / tool calls / answers, operates
  Windows apps, 360M tokens free, Unlimited Agents / Full Autonomy (Pro), six themes.
