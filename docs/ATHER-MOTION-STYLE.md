# ATHER MOTION STYLE — universal default for every Ather reel

This is the **default motion language** for all Ather edits. Any agent, on any reel
project, reads this first and builds in this style unless the owner says otherwise.
It is deliberately project-agnostic: it is NOT tied to Gemini, PaperPit, Spotify or
any single reference. If a project has no explicit override, **this is the style.**

Authority: owner (Atharva). Source reference measured 2026-12-13: the “Pintreset”
kinetic concept loop (Instagram `DgXYGwOtrsn`), because the owner pointed at it and
said: *“I like this type of edits — transitions, morphs, convert, zooms. Learn this
style.”* The owner’s rejection of a prior cut was: *“looks like a slideshow — not my
style.”* This document exists so that never happens again.

---

## 0. THE ONE LAW

**A reel is one continuous piece of matter changing state — never a sequence of slides.**

If an object, logo, panel or card disappears and a different thing appears in its place,
that is a slideshow. If the same object **moves, scales, floods with colour, folds, or
morphs** into the next thing while the camera follows it, that is the style.

Every transition must answer: **what object survives the cut, and how does it change?**
If nothing survives, redesign the transition.

---

## 1. THE NON-NEGOTIABLES

1. **No dissolves.** No cross-fades of whole scenes or of elements to black/white and back.
   Opacity may snap in ≤ 2 frames only when unavoidable; it is not a transition.
2. **No bare fades.** A fade-in from black/white is a defect unless it is an
   overexposed bloom *impact* (≤ 3 frames) or a deliberate dip with the subject carried.
3. **Continuous micro-motion.** Nothing sits frozen. Every element drifts, breathes,
   floats, orbits or parallaxes. A still frame reads as dead.
4. **One object persists through each transition** (the “anchor”): logo, pill, card,
   wordmark, document. The anchor is continuous; the world changes around it.
5. **Accelerate into cuts, arrive fast.** Motion speed peaks *through* the edit; the next
   state arrives slightly scaled/offset and resolves. Never ease slowly into a landing.
6. **Camera is real.** Push-in, punch-zoom, orbit, shake on impact. The frame is a camera,
   not a canvas.
7. **60 fps for square/loop social; 30 fps only when the platform forces it.** Motion at
   60 fps is what makes “jiggly fast” read as premium instead of choppy.
8. **Colour is a transition tool.** Red/blue/brand floods, background dips to black,
   radial blooms — the palette changes *carry* the cut. Use them instead of fades.
9. **Loop-friendly.** The last frame should be able to cut back to the first.
10. **Legibility is sacred.** Captions, wordmarks, numbers: correct, centered, never clipped.
    Motion never obscures meaning.

---

## 2. THE TRANSITION GRAMMAR (copy these mechanics)

These are the measured mechanics of the accepted reference. Build every Ather reel from
this vocabulary. Each has a signature, a duration, and an easing.

### T1 — Zoom-through (the workhorse)
Camera **accelerates** into a target element until it fills the frame; the element then
becomes the next state.
- Speed: accelerate into the cut (ease-in / expo.in), peak on the cut, land resolving.
- Duration: 0.35–0.55 s.
- Anchor: the element you zoom into.
- Example (&lt;3.35 s): scattered idea-cards are orbited, camera dives into the cluster,
  the cards **implode into the logo** on a pink bloom.

### T2 — Element morph / convert
The anchor keeps its position and changes **shape/identity** (text→logo, pill→dot,
doc→page, button→pill).
- Same centre. Overlap the two states so nothing “appears”.
- Duration: 0.18–0.32 s.
- Never cut between the two states; interpolate the shape.
- Example: search pill → overexposed white pill → red pill (one object, three states).

### T3 — Colour flood / dip-to-black
A brand colour **wipes or floods** across the frame (or the object), and the background
**dips to the next colour** (e.g. white → black) while the anchor persists.
- Flood: 0.10–0.20 s; dip: 0.10–0.18 s; hold carries the subject.
- This is the correct alternative to a fade.
- Example (&lt;7.45 s): red floods the pill, background dips to black, red pill survives on black.

### T4 — Radial bloom / burst
A soft brand-coloured **radial gradient blooms** from a point; cards/elements **burst
outward** from the logo to fill the frame, or collapse inward into it.
- Bloom rise: 0.08–0.15 s to full; settle slower.
- Cards fly on arcs with slight overshoot, never linear.
- Example (&lt;9.73 s black→pink; &lt;3.35 s cards→logo; &lt;14.7 s logo→cards→wordmark).

### T5 — Typography morph
A wordmark **reflows into new words** by letters dropping/adding/rearranging, not a fade.
- Persist one or two letterforms across the change to sell continuity.
- Per-letter stagger 30–70 ms; never a uniform block swap.
- Example: “Pintreset” → “Out of ideas?” (the P/t persist; the rest composes in).

### T6 — Impact hold with breathing
After a big transition the subject **bobs / breathes** on a flooded background (e.g. logo
on black) — the only near-static beat, and it still moves (scale 1.0↔1.02, 2–4 px drift).
- Duration: 1.5–2.5 s max; never longer without a new beat.

### T7 — Punch-in landing
Every landing gets a tiny camera impact: 3–6 px shake over ~0.3 s + scale settle
(1.04→1.0, expo.out). Sells weight.

---

## 3. EASING & DURATION BUDGET (exact)

Use custom curves, never bare `ease`/`linear` on entrances.

```
--ease-out:    cubic-bezier(0.23, 1, 0.32, 1)      /* enters / resolves / reveals */
--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1)     /* on-screen moves, morphs */
--ease-in:     cubic-bezier(0.64, 0, 0.78, 0)      /* accelerate into a cut only */
--expo-out:    cubic-bezier(0.16, 1, 0.3, 1)       /* punch-in landings, blooms */
--expo-in:     cubic-bezier(0.7, 0, 0.84, 0)       /* exits toward camera */
```

| Beat | Duration |
|---|---|
| Zoom-through | 350–550 ms |
| Morph / convert | 180–320 ms |
| Colour flood / dip | 100–200 ms |
| Bloom impact | 80–150 ms |
| Punch-in shake | 250–350 ms |
| Per-letter stagger | 30–70 ms |
| Breathing hold | 1.5–2.5 s |

Rule of thumb: **if a tween can be 0.3 s instead of 0.5 s, it should be.**

---

## 4. THE REFERENCE, MEASURED (proof, not vibes)

Source `DgXYGwOtrsn`: 1080×1080, **60 fps**, 1772 frames, 29.55 s = a **14.77 s loop ×2**.
Per-frame mean-diff analysis (0–255): cuts/dips spike 20–220; morphs sit 10–20; a true
static would be &lt; 2 (never occurs except the intended black hold, which still breathes).

| Time (s) | Beat | Mechanic |
|---|---|---|
| 0.00–0.13 | open | bright light; wordmark on light |
| 0.58–2.10 | A | wordmark morph + idea-cards fly in / orbit; continuous |
| 2.97–3.35 | A→B | **accelerating zoom** into the card cluster (diff climbs 8→21) |
| 3.35–3.55 | zoom-through | cards **implode into the logo** on a pink bloom; overexposed |
| 3.55–7.35 | hold | logo / search scene on light; cards constellation; gentle drift |
| 7.35–7.52 | B→C | **red flood + dip to BLACK**; pill survives |
| 7.52–9.70 | hold | logo bobbing on black (the only near-static beat; still breathing) |
| 9.73 | C→D | **hard cut black → pink radial bloom** (diff 220) |
| 9.73–14.70 | D | bloom + cards burst outward + wordmark reveal |
| 14.77 | loop | cuts back to open |

**Key insight:** almost no bare fades. Transitions are zoom-throughs, card-implosions,
colour floods, dips-to-black, bloom bursts and wordmark morphs. The “cut” is hidden inside
motion or a colour flood.

Reproduce this measurement yourself:

```bash
ffmpeg -i ref.mp4 -vf "tblend=all_mode=difference,signalstats,metadata=print:key=lavfi.signalstats.YAVG" -f null -
# or, exact: extract frames then per-frame |Δ| in Python (numpy/PIL), flag >22 cut, >11 move
```

---

## 5. HOW TO BUILD IT (agent checklist)

Before any render:

1. **Storyboard in transitions, not scenes.** For each beat write: anchor object → next
   state → mechanic (T1–T7) → duration. If a beat has no anchor, redesign it.
2. **One paused deterministic timeline** (GSAP `window.__timelines[...]`, seek per frame).
   No wall-clock animation. `fromTo` needs `immediateRender:false` when scheduled after 0.
3. **Zoom lives on an inner wrapper** with a fixed `transform-origin` chosen at build time.
4. **Motion blur in post** (`scripts/mblur.py`, blend 0.15/0.30/0.55) inside transition
   windows only (~10–20 frames each), never CSS blur on big elements.
5. **Probe every transition**: render t−1 frame, the cut, t+2–6 frames; inspect at 4× crop.
   No full render until the strip is clean.
6. **Render**, mux audio, verify md5 + ffprobe + a 4-up QC tile.
7. **Deliver** mp4 + poster + preview grid; md5 both ends.

### Build-time self-check (reject your own cut if any is true)
- Any scene fades in/out from black/white as the transition → **fail**.
- Any element appears from nowhere instead of morphing from the anchor → **fail**.
- Two consecutive frames with near-zero change outside a breathing hold → **fail**.
- Easing is `ease`/`linear` on an entrance or a landing → **fail**.
- A transition is a scene swap rather than an object changing state → **fail**.

---

## 6. APPLYING TO EXISTING PROJECTS

- **PaperPit commercial** (v3 was rejected as “slideshow”): rebuild the transitions as
  T1/T2/T3/T4 — the chart, order ticket, journal sheet and logo must be **anchors** that
  persist and morph; the background dips/floods with brand colour; the chart draw is a
  camera move, not a panel that fades in. See `paperpit-commercial/LEDGER.md`.
- **Any new reel**: start here. Only the brand palette and content change; the grammar
  above is fixed.

---

## 7. WHEN THE OWNER SAYS…

- *“looks like a slideshow”* → a transition lost its anchor; rebuild as a morph/zoom/flood.
- *“same transitions”* → copy the mechanics (T1–T7), not just the layout.
- *“frame by frame”* → produce contact sheets + transition strips at 1× time and read them.
- *“faster”* → shorten toward the low end of the duration budget on every beat.

---

*Living document. When a new reference is judged “my style”, append its measured
mechanics here. Never rewrite the laws above without the owner.*
