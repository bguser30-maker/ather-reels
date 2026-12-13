# LEDGER — PaperPit commercial

Cold-start state. Read `../docs/ATHER-MOTION-STYLE.md` and `../docs/REEL-METHOD.md` first.

## Owner verdict
- **v3 REJECTED** (2026-12-13): “looks like slideshow — not my style.” Root cause: discrete
  scene states / panels fading in, not true element-continuity morphs. The PaperPit v3
  (`index-v3.html`, rendered `out/paperpit_commercial_v3.mp4`) is kept only as the base to
  rebuild from — its timing, palette and layout are fine; its **transitions** are the problem.

## Required rebuild (per ATHER-MOTION-STYLE.md)
Recast every beat as an anchor-object transition (T1–T7), not a scene change:
- Dashboard → order ticket → chart → journal → logo are **anchors** that persist and morph.
- Chart draw = camera move / zoom-through, not a panel that fades in.
- Background **dips/floods** with brand colour (ink/cream/amber) instead of cross-fades.
- Colour change on the chart (amber→green) is a **flood along the line**, carried by the dot.
- End card = morph from the live chart/logo, never a separate slide.
- Square/loop option: 1080×1080, 60fps, loopable.

## Assets / files
- Composition: `index-v3.html` (base; transitions to be rebuilt), `index.html` (v2).
- Fast renderer: `fastrender.py` (headless Chrome/CDP, parallel, self-healing, `--resume`).
- Existing render (rejected): `out/paperpit_commercial_v3.mp4` (1920×1080, 30fps, 30.06s).
- Fonts: `assets/InstrumentSans.woff2`, `DMMono-400/500.woff2`. Palette: cream `#F4EFE6`,
  ink `#0A0C0E`, amber `#E9B44C`, gold `#ECBA55`, green `#16C784`, red `#F6465D`.

## Status
- [ ] Rebuild transitions to ATHER-MOTION-STYLE (in progress queue)
- [ ] Probe transition strips, then full render via `fastrender.py`
- [ ] Deliver mp4 + poster, md5 both ends
