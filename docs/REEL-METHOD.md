# REEL METHOD — how JARVIS builds Ather reels

Living document. Every edit job updates it. It records **how edits are made**, **the owner's
preferences**, and **what the last jobs taught us**, so no session ever starts from zero.

---

## 1. OWNER PREFERENCES (Atharva)

### Taste
- Same-to-same recreations: match the **reference's motion language**, not just its layout.
  When he says "same transitions" he means the *mechanics*: zoom-throughs, dips, morphs, blooms.
- "Jiggly fast ripples/zooms" = continuous micro-motion in every scene. Nothing may sit still.
  A scene that holds a static frame reads as dead to him.
- Premium, seamless, kinetic. No PPT energy, no bare fades between worlds.
- Brand: Ather. Cobalt `#2B4EFF` (deep `#1732C7`), cream `#F3EBDD`, paper `#FFFBF3`, ink `#17171C`.
  Match the brand color exactly — he checks.
- Text must be legible and correctly laid out. Typos, clipped words, off-center lockups = fail.
- Faster transitions > slow elegance. If a tween can be 0.3s instead of 0.5s, it should be.

### Workflow
- Long jobs run in the background; never block him. No `sleep` in commands he watches — poll across turns.
- Deliver finished artifacts to phone storage automatically, md5-verified both ends:
  `/storage/emulated/0/MT2/apks/<Project>/`
- Interim deliveries are allowed ("deliver with problems idc") — deliver early, fix, then re-render.
- He reviews on the phone, often frame-scrubbing. Anything that flashes black/blank for 2+ frames is a defect.
- Every major delivery gets: mp4 + poster.jpg + (when useful) preview grid.

### Feedback signals (decoded)
- "good/passed" = do not touch it again.
- "nah broo watch it carefully AGAIN" = the mechanics are wrong; go back to the reference and measure.
- "frame by frame" / "contact sheet leaving 3+ frames" = he wants evidence of real frame analysis,
  not eyeballing a thumbnail. Always produce contact sheets and read them.

---

## 2. HOW AN EDIT IS MADE (pipeline)

### Stage 0 — reference intake
1. `ffprobe` the reference (fps, size, duration, frames).
2. Extract every frame at 30fps (`ffmpeg -vf fps=30`), 1-indexed filenames `0001.png`.
3. Build contact sheets **in passes**, each skipping at least 3 frames (step 4), 6 cols x 5 rows,
   each tile 320x180, with `frame index + time` burned into the corner. Read every sheet.
4. Build **transition strips**: 12–16 consecutive frames at 480–640px per tile around each cut.
   This is where the real transition mechanics are visible.
5. Measure, don't guess:
   - per-frame diff: `tblend=all_mode=difference,signalstats` → `YAVG`; hard cuts spike 10–170,
     morphs only 10–20.
   - scene scale over time: compare bounding boxes of the same element at two frames.

### Stage 1 — composition
- HyperFrames-style contract: 1280x720 (or 1080x1920), one **paused** GSAP timeline at
  `window.__timelines['<id>']`, renderer seeks `tl.time(t)` per frame. No wall-clock CSS animation.
- Determinism rules:
  - `gsap.fromTo` needs `immediateRender:false` when its tween is scheduled later than time 0,
    otherwise its from-state leaks into earlier frames.
  - Never CSS-transform an SVG `<g>` that GSAP also transforms — drive attributes instead.
  - First-frame trap: a `tl.set(el,{autoAlpha:1},0)` is not applied on the very first capture.
    Fix: give the opening scene inline `style="opacity:1;visibility:visible"`.
  - `display` toggles on typewriter chars are fine (GSAP reverts them on backward seek).
- Typewriter lockups: chars default `display:none`, revealed with `display:inline-block` + y/alpha
  pop per char, so the lockup grows and stays optically centered. Never reserve full width.
- Camera: every scene gets a slow drift (`scale` 1.0 → 1.02–1.06 over the scene), and every cut a
  punch-zoom entry (1.06–1.09 → 1.0, power3.out) or the reference's own mechanic.

### Stage 2 — probing (never skip)
- `node scripts/snap.mjs <abs>/index.html <outdir> "<t1,t2,...>" <timeline-id>` produces PNG stills.
- Probe every transition mid-point AND both sides (t-1frame, t, t+2frames).
- Inspect at 4x zoom crops of the affected region. Low-res thumbnails lie.
- Only after probes are clean does a full render start.

### Stage 3 — render
- `node scripts/render.mjs frames 0 413` = one Chromium, ~0.4–1.0s/frame at 720p.
- Then mux: `ffmpeg -framerate 30 -i frames/f%04d.png -i audio/track.wav -c:v libx264 -crf 17 ...`.
- Verify: ffprobe duration/size + md5 + re-extract frame 0 + a 4-up QC tile from the mp4.
- Deliver: copy to phone dir, `chmod 666`, `sync`, md5 both ends.

### Stage 4 — delivery report
- Facts only: size, md5, duration, resolution, path. No claims without a command output behind them.

---

## 3. REFERENCE TRANSITION CATALOG (measured, 2026-12-12)

Source: Gemini 3 launch reel, 1916x1080, 30fps, 413 frames (13.77s).

| Time | Event | Mechanic (frame-accurate) |
|------|-------|---------------------------|
| 0.00–0.13 | open | white frame; a blue glow blob grows at center |
| 0.27–0.6 | sparkle | sparkle pops with a huge bloom; settles by 0.6 |
| 1.0–1.87 | type | "Gemini 3" types on, second word quieter |
| 2.17 | A→B | **hard cut** (diff YAVG 167); dark dotted letter appears already at ~1.1x |
| 2.2–3.4 | B drift | slow continuous zoom of the whole lockup (dots keep twinkling) |
| 3.4–3.93 | B zoom | **accelerating zoom-in** to ~1.6–1.9x; dots grow, wordmark leaves frame |
| 3.93 | B→C | scene dims out in ~2 frames (near-black at 3.95), then chat fades in from black |
| 4.0–4.2 | C entry | dot-matrix background, "Hi Maxmill", question reveals with a blur/wipe |
| 4.3–5.6 | C build | composer rises from below, chips pop, cursor appears |
| 6.4–6.5 | C jiggle | whole UI shakes 2–3 frames (camera jitter / motion blur) |
| 7.9–8.35 | C→D zoom | **camera zooms into the Upload Document button** until it fills the frame |
| 8.4–8.55 | morph | button becomes an overexposed white pill, then settles to blue "Analyzing…" |
| 8.6–10.5 | D hold | pill breathes light; spinner turns; subtle scale pulse |
| 10.6–10.8 | D→E | pill shrinks to a dot; document panel **grows out of the center** |
| 10.8–11.35 | E | document visible, scrolling fast (only ~0.7s of screen time) |
| 11.4–11.55 | E→F | document floods blue, shrinks into a glowing card, then a glowing dot |
| 11.55–11.9 | F bloom | sparkle pops with bloom on dark |
| 12.5–13.1 | F type | "Gemini 3" types in; holds to 13.77 |

**Key insight:** the reference has almost no bare fades. Its transitions are cuts with punch,
zoom-throughs, dips-to-black, bloom-morphs, and "shrink into light" exits. Reproduce those.

---

## 4. LESSONS LOG (append newest last)

- 2026-12-12 · A contact sheet at 0.5s steps hides everything that matters; transitions live in
  3–8 frame windows. Always do dedicated transition strips at 1x time.
- 2026-12-12 · The reference's "jiggle" is mostly **continuous zoom + shake**, not extra particles.
- 2026-12-12 · Frame 0 rendered black: `tl.set(autoAlpha:1)` at t=0 isn't applied before the first
  screenshot. Inline `opacity:1;visibility:visible` on the opening scene fixes it.
- 2026-12-12 · Ripple rings must be subtle (1.5px, ≤30% alpha). At 2px/85% they read as a bullseye
  sitting on top of the wordmark.
- 2026-12-12 · `power3.out` on a 0.5s wipe completes ~94% by mid-tween — use `none` (linear) for wipes.
- 2026-12-12 · `filter: blur(90px)` on large elements costs ~4s/frame. Radial gradients only.
- 2026-12-12 · Zooming a scene requires a stable `transform-origin` decided at build time; changing
  origin later re-renders all earlier frames around the new origin. Put the zoom on an inner wrapper.

## v3 — reference transition mechanics (2026-12-12)

- **A→B is the only hard cut** (2.17s). Everything else is a morph: dip-to-black 1–2 frames (B→C), zoom-through
  into the CTA (C→D), white bloom swap → pill, pill shrink → doc grows from center, doc floods blue → shrinks →
  sparkle bloom → wordmark. Build transitions as *elements changing state*, never as scene swaps.
- **Zoom-through**: put the camera zoom on an inner wrapper (`.chatzoom`) with an explicit `transform-origin` at the
  target button's center. Changing origin later re-renders earlier frames around the new origin — set it once in CSS.
- **White bloom seam**: a white rounded bar is the cheat that hides a scene swap. Fade the zoomed button's LABEL out
  ~0.2s before the bloom (a giant 2x label ghost bleeding under the bloom looks broken); keep the blue surface.
- **Bloom must be opaque at the impact frame** — fading it too early leaves a gray slab (white at 0.7 alpha over
  navy reads gray). Hold alpha 1 until the impact frame, then fade in ~0.12s.
- **Pill → document**: shrink the pill to ~0.24 while growing the doc from `scale:0.22` in 0.22s; same center,
  overlapping so nothing "appears", it converts.
- **Endcard**: doc floods with a `mix-blend-mode:screen` wash, shrinks, sparkle pops to ~1.6 then settles — no rings
  (rings at that size read as a bullseye).
- Render cost on this phone: 413 frames ≈ 246s at 1280×720 (`--disable-gpu`, one worker).

## v4 — WHITE GRADIENT + AE TRANSITION DOCTRINE (2026-12-12, owner-approved)

Owner verdict on v3: "transitions look Made by AI" → research + rewrite. Owner answered "all white"
for the re-skin and asked for the Ather logo endcard.

### White-gradient rule (owner directive)
- Whole reel on white gradient: `#ffffff → #f3f5fa → #e7ebf4`, faint cobalt bloom, blue-gray dot grid.
- Ink text `#14161d`, cobalt `#2B4EFF`, doc = white paper panel with ink body and soft shadow.
- Consequences to remember: a white flash is invisible on white — the cut punch comes from the hard cut
  itself plus a SOFT blue radial bloom (never a hard rounded-rect flash; it leaves a gray ghost).

### AE transition grammar (what makes it read human, not AI)
1. **Speed peaks through the cut.** Clip A accelerates into the edit; clip B arrives at ~0.55 scale and
   zooms out to 1.0. The eye reads one continuous camera push. (AE: speed graph peaks exactly on the cut.)
2. **No dissolves.** Never fade a scene or its elements in/out. Elements are carried by the zoom; the cut
   hides inside the motion. Opacity snaps in <= 2 frames when unavoidable.
3. **Punch-in entries.** The document starts at 0.62 and slams to 1.05 (expo.out) then settles to 1.0
   (owner's exact note: "the document one zooms in"). Pill arrives 0.55→1.0 expo.out.
4. **Exit toward camera.** Doc floods blue and scales 1.0→1.32 (expo.in), sparkle pops 0.35→1.65 expo.out.
5. **Shutter motion blur in post.** `scripts/mblur.py` blends each frame with its two predecessors
   (0.15/0.30/0.55) inside tight transition windows (~10–20 frames each). Real smear, no CSS blur cost.
6. **Camera impacts at every landing** (3–6px shake over ~0.3s) + continuous low-amplitude drift.

### Timeline skeleton (reference-locked)
- 413 frames @30fps = 13.7667s. Only hard cut: 2.17s (A→B).
- B→C 3.93 (B zoom peaks at 2.35 → C 0.55→1.0) · C→D 8.35 (dive 2.7 expo.in → pill 0.55→1.0)
- D→E 10.52 (pill punches up 1.2 → doc 0.62→1.05) · E→F 11.78 (doc 1.32 expo.in → sparkle 1.65)
- Endcard: white gradient + Ather sparkle + "Ather Desk" typed.

### Render/deliver pipeline
```
rm -rf frames && mkdir frames
setsid nohup bash render-gemini.sh >/dev/null 2>&1 < /dev/null &   # render → mblur → mux
# poll logs/render.log; deliver: cp to phone, chmod 666, sync, md5 both ends
```
413 frames ≈ 4–5 min on this phone (one chromium worker, no blur, snapshots first).

## v5 — UNIVERSAL STYLE DOCTRINE (2026-12-13, owner-directed)

The default motion language for ALL Ather reels now lives in
**`docs/ATHER-MOTION-STYLE.md`**. Read it before any edit. It is project-agnostic
(not Gemini-specific). It was written because the PaperPit v3 cut was rejected as
"slideshow — not my style", and the owner pointed at a new reference to learn:

Reference `DgXYGwOtrsn` ("Pintreset" kinetic loop): 1080×1080, 60fps, 1772 frames,
29.55s = 14.77s loop ×2. Measured mechanics:
- &lt;3.35s glowing cards spiral-**implode** into the brand mark on a pink field (not a white flash).
- &lt;7.45s background dims white→grey→black while the pill holds; pill **floods red** (−> red “Search” pill on black).
- 9.73s one earned **hard cut** black → pink radial bloom (diff 220).
- &lt;4.3s the logo squircle **converts** to a red text caret, then a search field grows around it; live typing “How to get inspiration?”.
- 9.7–14.7s **radial constellation** of cards on spokes bursts out and collapses; end **letter morph** dot → “i” → wordmark “Pintreset” (black→red). Opening line is “Out of ideas?”.
- 60fps; almost no bare fades; every transition carries an anchor object.

Doctrine summary (full detail in the style doc): one law — a reel is one continuous
piece of matter changing state, never a sequence of slides; no dissolves/bare fades;
continuous micro-motion; element-continuity morphs (T1–T7); accelerate into cuts;
colour floods and dips carry transitions; 60fps for square/loop.

PaperPit: v3 rejected as slideshow → rebuild transitions as anchors (see
`paperpit-commercial/LEDGER.md`).
