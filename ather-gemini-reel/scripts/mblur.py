#!/usr/bin/env python3
"""Post shutter-blur (AE motion-blur emulation) for transition windows only.
Blends each frame with its two predecessors inside marked windows, so crash
zooms/cuts read with real shutter smear instead of crisp CSS steps.
"""
import sys
from PIL import Image, ImageChops

# 1-based frame numbers (inclusive), 30fps
WINDOWS = [
    (112, 128),   # B accelerating -> cut into C
    (234, 254),   # C dive -> pill
    (311, 325),   # pill -> doc punch-in
    (344, 362),   # doc at camera -> sparkle
]

W = [(0.15, 2), (0.30, 1), (0.55, 0)]  # oldest, nearer, current

def blend_window(start, end, frames_dir='frames'):
    names = [f'{frames_dir}/f{n:04d}.png' for n in range(start, end + 1)]
    imgs = []
    for p in names:
        try:
            imgs.append(Image.open(p).convert('RGB'))
        except FileNotFoundError:
            imgs.append(None)
    out = []
    for idx in range(len(imgs)):
        cur = imgs[idx]
        if cur is None:
            continue
        acc = cur.point(lambda v: 0)
        total = 0.0
        for wt, back in W:
            j = idx - back
            if j >= 0 and imgs[j] is not None:
                acc = ImageChops.add(acc, imgs[j].point(lambda v, f=wt: int(v * f)))
                total += wt
        if total > 0:
            scale = 1.0 / total
            acc = acc.point(lambda v, s=scale: min(255, int(v * s)))
        out.append((names[idx], acc))
    for p, im in out:
        im.save(p)
    print(f'mblur {start}-{end}: {len(out)} frames')

if __name__ == '__main__':
    for a, b in WINDOWS:
        blend_window(a, b)
    print('mblur done')
