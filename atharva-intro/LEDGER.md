# LEDGER — Atharva Khare intro reel

Reference: https://www.instagram.com/reel/Dg4RHh8NhX5/
Output: out/atharva_intro.mp4 (+ deliveries/)

## 2026-12-15 — EDITING PASS: reference motion language implemented

Owner complaint: graphics fine, but the EDITING was not recreated — it read like a
slideshow. The reference has continuous motion, not held frames.

Forensics (ref/): per-frame bg cuts (compare.py), scale/pan (motion.py), 1s frame strips
(ref/half/s00..s16.png) studied frame-by-frame for the first half. Key measured behaviour:
  - 0-2.1  words build one-by-one, block re-centres, slow push-in.
  - ~1.85  RED WIPES IN FROM THE RIGHT while the text PERSISTS and re-colours (not a cut).
  - 2.1-4.5 NAME types letter-by-letter under a continuous ZOOM-IN, dark-on-red; red drains.
  - 4.5-5.5 app icons ORBIT the pill continuously with motion blur, spin into the card.
  - 5.4-7.3 card COUNTS UP while scaling, then contracts to a point under a white bloom.
  - 7.3-9.0 line TYPES while panning right, then SLIDES OFF LEFT (orange vignette closes in).
  - 9.0+    blue pill ENTERS from bottom-left, whole frame pans left, caption karaoke.

Changes made in index.html (S1-S6):
  - Added `.cam` wrapper per scene + camera table (scale/pan) = continuous push-in / pan.
  - S1: push 1.0->1.06 + red `#rf1` clip-path wipe from the right behind the text.
  - S2: zoom 1.0->1.17, name typed letter-by-letter, dark text on red, drain-to-white.
  - S3: `#orbit3` full-scene layer rotates 30deg/s; icons orbit; pill counter-rotated upright;
        orbit blur ramps into the card.
  - S4: card scale 0.88->1.07 while count Day 1->30 (id big4), then collapse + white bloom4.
  - S5: line types while panning right (+74px), then slides off left (-660px).
  - S6: search pill enters from bottom-left (translate+scale), frame pans left 0->-175px.

Deviations accepted: recorded 10 scene cuts vs reference 20 — the reference's extra cuts are
sub-beats inside these scenes (typing/orbit/count/pan), which are now reproduced as continuous
intra-scene motion rather than hard cuts.

## Render + verification (real)
  ffprobe: h264 1080x1200 yuv420p 60/1 1971 frames 32.850s; AAC 48k stereo 32.832s.
  volumedetect: mean -17.6 dB, peak -1.0 dB.
  MD5 EAA687245C538DC46D22E20F20E70437   size 6,726,914 B.
  Export frame-strip (qc/sheet_export.png) confirms in the encoded file: red flood from the
  right (1.9), name typing (2.7/3.2/3.75), icons orbiting (4.8/5.1/5.4 moved), count
  Day12->Day27 (6.1/6.45), typing pan (7.9/8.2), blue pill entry (9.1).
  deliveries/ md5 == master md5.
