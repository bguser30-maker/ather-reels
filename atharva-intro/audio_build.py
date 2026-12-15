import numpy as np, wave, json
from pathlib import Path

ROOT = Path(r"C:\Users\MY PC\Documents\edits\ather-reels\atharva-intro")
SR = 48000
DUR = 32.9
N = int(SR * DUR)
rng = np.random.default_rng(7)

def env_adsr(n, a, d, s, r, sr=SR):
    a, d, r = [max(1, int(x * sr)) for x in (a, d, r)]
    e = np.ones(n)
    a = min(a, n); d = min(d, n - a); r = min(r, n - a - d)
    e[:a] = np.linspace(0, 1, a)
    if d: e[a:a + d] = np.linspace(1, s, d)
    if n - a - d > 0: e[a + d:n - r if r else n] = s
    if r: e[n - r:] = np.linspace(s, 0, r)
    return e

def note(f, t, dur, amp=0.2, kind="rhodes"):
    n = int(dur * SR)
    i = int(t * SR)
    if i >= N: return
    n = min(n, N - i)
    tt = np.arange(n) / SR
    if kind == "rhodes":
        x = (np.sin(2*np.pi*f*tt) + 0.35*np.sin(4*np.pi*f*tt) + 0.12*np.sin(6*np.pi*f*tt))
        x *= np.exp(-tt * 2.6)
        x *= env_adsr(n, 0.012, 0.1, 0.75, 0.25)
    elif kind == "pad":
        x = (np.sin(2*np.pi*f*tt) + 0.5*np.sin(2*np.pi*f*1.005*tt)
             + 0.25*np.sin(2*np.pi*f*0.5*tt))
        x *= env_adsr(n, 0.6, 0.3, 0.8, 0.9)
    elif kind == "sub":
        x = np.sin(2*np.pi*f*tt) * np.exp(-tt * 3.0)
        x *= env_adsr(n, 0.005, 0.05, 0.9, 0.15)
    else:
        x = np.sin(2*np.pi*f*tt) * np.exp(-tt * 8)
    BUF[i:i+n] += x[:n] * amp

BUF = np.zeros(N)

def kick(t, amp=0.5):
    i = int(t * SR); n = int(0.28 * SR)
    if i >= N: return
    n = min(n, N - i)
    tt = np.arange(n) / SR
    f = 120 * np.exp(-tt * 26) + 42
    x = np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-tt * 9)
    BUF[i:i+n] += x * amp

def hat(t, amp=0.09, dur=0.05):
    i = int(t * SR); n = int(dur * SR)
    if i >= N: return
    n = min(n, N - i)
    x = rng.standard_normal(n) * np.exp(-np.arange(n)/SR * 90)
    x = np.diff(np.concatenate([[0], x]))
    BUF[i:i+n] += x * amp

def noise_sweep(t, dur, f0, f1, amp=0.3, q=1.0):
    i = int(t * SR); n = int(dur * SR)
    if i >= N: return
    n = min(n, N - i)
    x = rng.standard_normal(n)
    # simple one-pole bandpass sweep via time-varying coefficient
    y = np.zeros(n)
    z1 = z2 = 0.0
    fs = np.linspace(f0, f1, n)
    for k in range(n):
        f = fs[k]
        w = 2*np.pi*f/SR
        r = 0.995
        b0 = (1 - r)
        z1 = b0 * x[k] + r * (np.cos(w)) * z1
        y[k] = z1
    e = np.sin(np.linspace(0, np.pi, n)) ** 1.5
    BUF[i:i+n] += y * e * amp

def impact(t, amp=0.55):
    i = int(t * SR); n = int(0.5 * SR)
    if i >= N: return
    n = min(n, N - i)
    tt = np.arange(n) / SR
    f = 90 * np.exp(-tt * 12) + 34
    x = np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-tt * 6)
    y = rng.standard_normal(n) * np.exp(-tt * 30) * 0.3
    BUF[i:i+n] += (x + y) * amp

def pop(t, f=880, amp=0.16):
    i = int(t * SR); n = int(0.09 * SR)
    if i >= N: return
    n = min(n, N - i)
    tt = np.arange(n) / SR
    x = np.sin(2*np.pi*f*tt*np.exp(-tt*6)) * np.exp(-tt * 28)
    BUF[i:i+n] += x * amp

def click(t, amp=0.07, hp=True):
    i = int(t * SR); n = int(0.035 * SR)
    if i >= N: return
    n = min(n, N - i)
    x = rng.standard_normal(n) * np.exp(-np.arange(n)/SR * 260)
    if hp: x = np.diff(np.concatenate([[0], x]))
    BUF[i:i+n] += x * amp

def glitch(t, dur=0.5, amp=0.13):
    i = int(t * SR); n = int(dur * SR)
    if i >= N: return
    n = min(n, N - i)
    x = rng.standard_normal(n)
    hold = 40
    x = np.repeat(x[::hold], hold)[:n]
    x = np.round(x * 6) / 6
    BUF[i:i+n] += x * amp

def sparkle(t, amp=0.1):
    for k, f in enumerate((1760, 2349, 3136)):
        i = int((t + k * 0.045) * SR); n = int(0.18 * SR)
        if i >= N: continue
        n = min(n, N - i)
        tt = np.arange(n) / SR
        BUF[i:i+n] += np.sin(2*np.pi*f*tt) * np.exp(-tt * 22) * amp

# ---------- music bed: 72 BPM, Am - F - C - G ----------
bpm = 72
beat = 60 / bpm
bar = beat * 4
chords = [
    (110.00, [220.0, 261.63, 329.63]),   # Am
    (87.31, [174.61, 220.0, 261.63]),    # F
    (130.81, [261.63, 329.63, 392.0]),   # C
    (98.00, [196.0, 246.94, 293.66]),    # G
]
t = 0.0
bi = 0
while t < DUR - 0.2:
    root, ch = chords[bi % 4]
    note(root/2, t, bar*0.95, amp=0.16, kind="sub")
    for f in ch:
        note(f, t, bar*0.98, amp=0.055, kind="pad")
        note(f, t + beat*0.5, beat*1.2, amp=0.075, kind="rhodes")
    kick(t, 0.32); kick(t + beat*2, 0.24)
    for k in range(8):
        hat(t + k*beat/2, 0.05 if k % 2 else 0.075)
    t += bar
    bi += 1

# ---------- SFX at measured beat points ----------
noise_sweep(1.85, 0.22, 2200, 500, 0.16)                 # into red
impact(2.06, 0.5); sparkle(3.55, 0.09)
noise_sweep(4.42, 0.18, 900, 3800, 0.13)
for k in range(5): pop(4.62 + k*0.16, 760 + k*110, 0.12)  # ring icons
noise_sweep(5.38, 0.2, 600, 2600, 0.12); impact(5.46, 0.34)
for k in range(3): pop(5.7 + k*0.12, 620, 0.09)
noise_sweep(6.85, 0.42, 3200, 260, 0.2)                   # zoom-out void
impact(7.3, 0.42)
# typing clicks (orange scene + blue search)
for wt in np.arange(7.55, 9.0, 0.058):
    click(wt, 0.055)
for wt in np.arange(9.05, 9.35, 0.07):
    click(wt, 0.05)
click(9.6, 0.05); click(9.75, 0.05)
noise_sweep(8.9, 0.25, 700, 2400, 0.12); impact(8.96, 0.3)
# karaoke word ticks
for wt in [9.07, 9.30, 9.58, 9.83, 10.15, 10.94, 11.20]:
    click(wt, 0.032)
# chips
for ct in [13.27, 14.09, 14.60]:
    pop(ct, 700, 0.11); click(ct + 0.02, 0.04)
noise_sweep(15.42, 0.3, 500, 3200, 0.16)                  # flood
impact(15.56, 0.3)
pop(15.51, 660, 0.12); pop(16.49, 740, 0.12)
noise_sweep(17.3, 0.35, 400, 3000, 0.15)                  # magenta in
impact(17.42, 0.4); sparkle(18.6, 0.08)
noise_sweep(20.3, 0.28, 2600, 600, 0.13); impact(20.46, 0.36)
for pt in [21.19, 22.09, 22.90]:
    pop(pt, 820, 0.1)
impact(24.4, 0.45); noise_sweep(24.3, 0.22, 3000, 800, 0.16)
glitch(24.95, 0.55, 0.1)
noise_sweep(25.6, 0.35, 1800, 400, 0.14)
for wt in [27.30, 27.42, 27.79]:
    pop(wt, 900, 0.11)
noise_sweep(28.7, 0.3, 600, 2800, 0.12)
for k in range(4):
    click(28.9 + k*0.22, 0.05)
impact(30.95, 0.3)
sparkle(32.05, 0.12)

# ---------- mix with VO + ducking ----------
w = wave.open(str(ROOT / "assets" / "vo.wav"))
vo = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768.0
vo = vo.reshape(-1, 2).mean(axis=1)
vo = np.pad(vo, (0, max(0, N - len(vo))))[:N]

# smooth VO envelope for ducking
env = np.abs(vo)
win = int(0.12 * SR)
env = np.convolve(env, np.ones(win)/win, mode="same")
duck = 1.0 - 0.55 * np.clip(env / 0.12, 0, 1)

music = BUF.copy()
# gentle low-pass (one-pole) on the bed for softness
a_lp = 0.22
lp = np.zeros_like(music)
acc = 0.0
for k in range(len(music)):
    acc = acc + a_lp * (music[k] - acc)
    lp[k] = acc
music = lp

mix = vo * 1.0 + music * duck * 0.55
peak = np.abs(mix).max()
mix = mix / max(peak, 1e-6) * 0.89
st = np.stack([mix, mix], axis=1)
out = (st * 32767).astype(np.int16)
p = ROOT / "assets" / "mix.wav"
ww = wave.open(str(p), "wb"); ww.setnchannels(2); ww.setsampwidth(2); ww.setframerate(SR)
ww.writeframes(out.tobytes()); ww.close()
print("wrote", p, "dur %.3f" % (len(mix)/SR), "peak %.3f" % np.abs(mix).max())
