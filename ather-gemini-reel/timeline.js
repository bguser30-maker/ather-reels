/* Ather Desk — Gemini-style launch reel · 13.77s · deterministic paused timeline
   v2: hard cuts · punch-zoom camera · sparkle ripples · breathing glows · bouncy icons */
(function () {
  const cid = 'ather-gemini-reel';
  const tl = window.__timelines[cid];

  /* ---------- split typed words into chars ---------- */
  function split(el) {
    const t = el.getAttribute('data-type') || '';
    el.innerHTML = Array.from(t)
      .map(c => '<span class="ch">' + (c === ' ' ? '\u00A0' : c) + '</span>')
      .join('');
  }
  ['aWord1', 'aWord2', 'bWord', 'fWord'].forEach(id => {
    const el = document.getElementById(id);
    if (el) split(el);
  });

  (function splitAsk() {
    const el = document.getElementById('cAsk');
    if (!el) return;
    const words = el.textContent.trim().split(/\s+/);
    el.innerHTML = words.map(w => '<span class="aw">' + w + '</span>').join('');
  })();

  function typeIn(sel, start, stagger, dur) {
    document.querySelectorAll(sel).forEach((c, i) => {
      const t = start + i * stagger;
      tl.set(c, { display: 'inline-block' }, t);
      tl.fromTo(c, { autoAlpha: 0, y: 7 },
        { autoAlpha: 1, y: 0, duration: dur || 0.1, ease: 'power2.out' }, t);
    });
  }

  /* ---------- camera impact + ripple helpers ---------- */
  function impact(t, amp) {
    tl.to('#stage', { x: amp, y: -amp * 0.5, rotation: amp * 0.1, duration: 0.045, ease: 'power1.out' }, t);
    tl.to('#stage', { x: -amp * 0.6, y: amp * 0.4, rotation: -amp * 0.08, duration: 0.05, ease: 'power1.inOut' }, t + 0.045);
    tl.to('#stage', { x: 0, y: 0, rotation: 0, duration: 0.18, ease: 'power2.out' }, t + 0.095);
  }
  function ring(sel, t) {
    tl.fromTo(sel, { autoAlpha: 0, scale: 0.85 },
      { autoAlpha: 0.3, scale: 1.25, duration: 0.2, ease: 'power2.out' }, t);
    tl.to(sel, { autoAlpha: 0, scale: 1.85, duration: 0.42, ease: 'power2.out' }, t + 0.2);
  }

  /* ---------- dotted letter "A" canvas ---------- */
  function seeded(a) {
    return function () {
      a |= 0; a = a + 0x6D2B79F5 | 0;
      let t = Math.imul(a ^ a >>> 15, 1 | a);
      t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
      return ((t ^ t >>> 14) >>> 0) / 4294967296;
    };
  }
  function drawDots() {
    const c = document.getElementById('dotA');
    if (!c) return;
    const ctx = c.getContext('2d');
    const off = document.createElement('canvas');
    off.width = 1280; off.height = 720;
    const o = off.getContext('2d');
    o.fillStyle = '#000';
    o.font = '900 560px Satoshi, "Cabinet", system-ui, sans-serif';
    o.textAlign = 'center';
    o.textBaseline = 'middle';
    o.fillText('A', 640, 372);
    const src = o.getImageData(0, 0, 1280, 720).data;

    ctx.clearRect(0, 0, 1280, 720);
    const gg = ctx.createRadialGradient(640, 360, 0, 640, 360, 470);
    gg.addColorStop(0, 'rgba(43,78,255,.30)');
    gg.addColorStop(0.55, 'rgba(43,78,255,.10)');
    gg.addColorStop(1, 'rgba(43,78,255,0)');
    ctx.fillStyle = gg;
    ctx.fillRect(0, 0, 1280, 720);

    const rnd = seeded(20251212);
    const step = 11;
    for (let y = 0; y < 720; y += step) {
      for (let x = 0; x < 1280; x += step) {
        const idx = (y * 1280 + x) * 4;
        if (src[idx + 3] > 130) {
          const jx = (rnd() - 0.5) * 7;
          const jy = (rnd() - 0.5) * 7;
          const r = 0.9 + rnd() * 1.7;
          const d = Math.min(1, Math.hypot(x - 640, y - 360) / 620);
          ctx.globalAlpha = 0.07 + rnd() * 0.08;
          ctx.fillStyle = '#3d63ff';
          ctx.beginPath(); ctx.arc(x + jx, y + jy, r * 3.8, 0, 6.2832); ctx.fill();
          ctx.globalAlpha = 0.55 + rnd() * 0.4;
          const g = 190 + Math.round(d * 55);
          ctx.fillStyle = 'rgba(' + g + ',' + (g + 10) + ',255,1)';
          ctx.beginPath(); ctx.arc(x + jx, y + jy, r, 0, 6.2832); ctx.fill();
        }
      }
    }
    ctx.globalAlpha = 1;
  }
  drawDots();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(drawDots);

  /* ---------- ambient background ---------- */
  tl.fromTo('#bg', { scale: 1, x: 0, y: 0 },
    { scale: 1.06, x: 10, y: -6, duration: 13.77, ease: 'sine.inOut' }, 0);

  /* ============ A · white brand typing (0 – 2.17) ============ */
  tl.set('#sA', { autoAlpha: 1, scale: 1.06 }, 0);
  tl.to('#sA', { scale: 1.0, duration: 0.5, ease: 'power3.out' }, 0);
  tl.to('#sA', { scale: 1.03, duration: 1.67, ease: 'sine.inOut' }, 0.5);

  tl.fromTo('#aBloom', { autoAlpha: 0, scale: 0.35 },
    { autoAlpha: 1, scale: 1, duration: 0.2, ease: 'power2.out' }, 0);
  tl.to('#aBloom', { autoAlpha: 0, scale: 1.7, duration: 0.55, ease: 'power2.out' }, 0.18);

  tl.fromTo('#aSpark', { autoAlpha: 0, scale: 0.2, rotation: -40 },
    { autoAlpha: 1, scale: 1, rotation: 0, duration: 0.55, ease: 'back.out(1.7)' }, 0.05);
  ring('#aSpark .r1', 0.42);
  // muted second ripple: ring('#aSpark .r2', 0.66);
  tl.to('#aSpark', { scale: 1.07, duration: 0.9, ease: 'sine.inOut', yoyo: true, repeat: 1 }, 1.0);

  typeIn('#aWord1 .ch', 0.5, 0.065, 0.1);
  typeIn('#aWord2 .ch', 0.92, 0.062, 0.1);

  tl.fromTo('#aCaret', { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.1 }, 0.44);
  tl.to('#aCaret', { autoAlpha: 0, duration: 0.16 }, 0.66);
  tl.to('#aCaret', { autoAlpha: 1, duration: 0.16 }, 0.84);
  tl.to('#aCaret', { autoAlpha: 0, duration: 0.16 }, 1.02);
  tl.to('#aCaret', { autoAlpha: 1, duration: 0.16 }, 1.2);
  tl.to('#aCaret', { autoAlpha: 0, duration: 0.16 }, 1.38);
  tl.to('#aCaret', { autoAlpha: 1, duration: 0.16 }, 1.56);

  tl.set('#sA', { autoAlpha: 0 }, 2.17);

  /* ============ B · dark dot letter + wordmark (2.17 – 3.93) ============ */
  tl.set('#sB', { autoAlpha: 1, scale: 1.09 }, 2.17);
  impact(2.17, 6);
  tl.to('#sB', { scale: 1.0, duration: 0.5, ease: 'power3.out' }, 2.17);
  tl.to('#sB', { scale: 1.22, duration: 0.9, ease: 'sine.in' }, 2.67);
  tl.to('#sB', { scale: 1.68, duration: 0.64, ease: 'power2.in' }, 3.32);
  tl.to('#sB', { scale: 1.92, duration: 0.24, ease: 'power2.in' }, 3.69);

  tl.set('#dotA', { autoAlpha: 1, scale: 1 }, 2.17);

  tl.fromTo('#bSpark', { autoAlpha: 0, scale: 0.4, rotation: -30 },
    { autoAlpha: 1, scale: 1, rotation: 0, duration: 0.3, ease: 'back.out(1.7)' }, 2.19);
  ring('#bSpark .r1', 2.24);
  tl.to('#bSpark', { scale: 1.1, duration: 0.7, ease: 'sine.inOut', yoyo: true, repeat: 1 }, 2.95);

  tl.fromTo('.wordshadow', { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.25, ease: 'power2.out' }, 2.2);
  typeIn('#bWord .ch', 2.19, 0.004, 0.09);

  tl.set('#sB', { autoAlpha: 0 }, 3.93);

  /* ============ C · chat + button zoom-through (3.93 – 8.35) ============ */
  tl.set('#sC', { autoAlpha: 1, scale: 1.045 }, 3.93);
  tl.fromTo('#sC', { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.09, ease: 'none' }, 3.93);
  tl.to('#sC', { scale: 1.0, duration: 0.55, ease: 'power3.out' }, 3.93);

  tl.fromTo('.dotgrid', { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.4, ease: 'power1.out' }, 3.95);
  tl.to('.dotgrid', { x: -14, y: -8, duration: 4.2, ease: 'sine.inOut' }, 4.0);

  tl.fromTo('#cSpark', { scale: 0.4, rotation: -20 },
    { scale: 1, rotation: 0, duration: 0.4, ease: 'back.out(1.8)' }, 3.97);
  tl.fromTo('.greet', { autoAlpha: 0, y: 14 }, { autoAlpha: 1, y: 0, duration: 0.28, ease: 'power2.out' }, 3.99);
  ring('#cSpark .r1', 4.0);

  tl.set('#cAsk .aw', { autoAlpha: 0, y: 30 }, 3.9);
  tl.to('#cAsk .aw', { autoAlpha: 1, y: 0, duration: 0.28, stagger: 0.045, ease: 'power2.out' }, 3.98);

  tl.fromTo('#cInput', { autoAlpha: 0, y: 220 },
    { autoAlpha: 1, y: 0, duration: 0.55, ease: 'power3.out' }, 4.5);
  tl.fromTo('.chip', { autoAlpha: 0, y: 30 },
    { autoAlpha: 1, y: 0, duration: 0.3, stagger: 0.05, ease: 'power2.out' }, 5.28);

  tl.fromTo('#cDoc', { autoAlpha: 0, scale: 0.3, y: -34, rotation: -14 },
    { autoAlpha: 1, scale: 1, y: 0, rotation: 0, duration: 0.42, ease: 'back.out(2.2)' }, 5.6);
  tl.to('#cDoc', { y: -9, rotation: 5, duration: 0.16, ease: 'sine.inOut', yoyo: true, repeat: 1 }, 5.82);

  // camera jitter like the reference
  impact(6.42, 3);
  impact(7.86, 2.4);

  // cursor arrives, hovers, clicks
  tl.set('#cCursor', { x: 736, y: 246 }, 6.9);
  tl.fromTo('#cCursor', { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.18 }, 7.05);
  tl.to('#cCursor', { x: 566, y: 288, duration: 0.5, ease: 'power2.inOut' }, 7.1);
  tl.to('#cCursor', { scale: 0.88, duration: 0.06, yoyo: true, repeat: 1, ease: 'power1.inOut' }, 7.62);

  // the composer becomes the glowing action, then the camera dives into it
  tl.to('#cBase', { autoAlpha: 0, duration: 0.16, ease: 'power1.out' }, 7.6);
  tl.to('#cDoc', { autoAlpha: 0, y: 12, scale: 0.7, duration: 0.16, ease: 'power2.in' }, 7.6);
  tl.fromTo('#cGlow', { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.18, ease: 'power2.out' }, 7.64);
  tl.to('#cGlow', { boxShadow: '0 0 100px 20px rgba(43,78,255,.95),inset 0 0 0 1px rgba(255,255,255,.5)', duration: 0.2, ease: 'sine.inOut', yoyo: true, repeat: 2 }, 7.7);
  tl.to('#cGlow span', { autoAlpha: 0, duration: 0.12, ease: 'power1.in' }, 8.18);

  tl.to('.greet, #cAsk, .chips, #cBase, #cDoc, #cCursor', { autoAlpha: 0, duration: 0.22, ease: 'power1.in' }, 7.92);
  tl.to('.chatzoom', { scale: 2.0, duration: 0.4, ease: 'power2.in' }, 7.9);
  tl.to('#sC', { autoAlpha: 0, duration: 0.02 }, 8.36);

  /* ============ D · analyzing pill (8.35 – 10.55) ============ */
  tl.set('#sD', { autoAlpha: 1, scale: 1 }, 8.35);
  impact(8.35, 4);
  tl.fromTo('#dFlash', { autoAlpha: 0, scale: 0.8 },
    { autoAlpha: 1, scale: 1.02, duration: 0.08, ease: 'power2.out' }, 8.3);
  tl.to('#dFlash', { autoAlpha: 0, scale: 1.12, duration: 0.12, ease: 'power2.out' }, 8.42);

  tl.fromTo('.glowbg', { autoAlpha: 0, scale: 0.72 },
    { autoAlpha: 1, scale: 1, duration: 0.4, ease: 'power2.out' }, 8.38);
  tl.fromTo('#dPill', { autoAlpha: 0, scale: 0.72, y: 12 },
    { autoAlpha: 1, scale: 1, y: 0, duration: 0.34, ease: 'power3.out' }, 8.36);
  tl.set('#dText', { autoAlpha: 0 }, 8.35);
  tl.set('#dSpin', { autoAlpha: 0 }, 8.34);
  tl.to('#dText', { autoAlpha: 1, duration: 0.1 }, 8.62);
  tl.to('#dSpin', { autoAlpha: 1, duration: 0.1 }, 8.66);
  tl.fromTo('.spinner', { rotation: 0 }, { rotation: 360, duration: 0.9, ease: 'none', repeat: -1 }, 8.66);

  tl.to('#dPill', { scale: 1.04, duration: 0.3, ease: 'sine.inOut', yoyo: true, repeat: 3 }, 8.85);
  tl.to('#dPill', { boxShadow: '0 0 110px 24px rgba(43,78,255,.85),inset 0 0 0 1.5px rgba(255,255,255,.45)', duration: 0.45, ease: 'sine.inOut', yoyo: true, repeat: 2 }, 9.0);
  tl.to('#sD', { scale: 1.02, duration: 1.6, ease: 'sine.inOut' }, 8.9);

  tl.to('#dPill', { scale: 0.24, autoAlpha: 0, duration: 0.14, ease: 'power2.in' }, 10.44);

  /* ============ E · document (10.55 – 11.52) ============ */
  tl.set('#sE', { autoAlpha: 1 }, 10.55);
  tl.fromTo('#eDoc', { autoAlpha: 0, scale: 0.22, rotation: -3, y: 10 },
    { autoAlpha: 1, scale: 1, rotation: 0, y: 0, duration: 0.22, ease: 'power3.out' }, 10.56);
  tl.to('#eDoc', { scale: 1.025, duration: 0.8, ease: 'sine.inOut' }, 10.8);
  tl.fromTo('#eDocInner', { y: 0 }, { y: -250, duration: 0.62, ease: 'none' }, 10.8);

  // exit: document floods blue and shrinks into light
  tl.to('#eWash', { autoAlpha: 1, duration: 0.18, ease: 'power1.in' }, 11.55);
  tl.to('#eDoc', { scale: 0.1, y: -10, autoAlpha: 0, duration: 0.18, ease: 'power2.in' }, 11.62);
  tl.set('#sE', { autoAlpha: 0 }, 11.8);

  /* ============ F · endcard (11.78 – 13.77) ============ */
  tl.set('#sF', { autoAlpha: 1 }, 11.78);
  tl.fromTo('#fBloom', { autoAlpha: 0, scale: 0.3 },
    { autoAlpha: 1, scale: 1, duration: 0.3, ease: 'power2.out' }, 11.79);
  tl.to('#fBloom', { autoAlpha: 0, scale: 1.22, duration: 0.6, ease: 'power2.out' }, 12.06);

  tl.fromTo('#fSpark', { autoAlpha: 0, scale: 0.2, rotation: -40 },
    { autoAlpha: 1, scale: 1.6, rotation: 0, duration: 0.24, ease: 'power3.out' }, 11.8);
  tl.to('#fSpark', { scale: 1.0, duration: 0.5, ease: 'power2.inOut' }, 12.1);

  typeIn('#fWord .ch', 12.52, 0.05, 0.1);
  tl.to('.end-lock', { scale: 1.04, duration: 1.0, ease: 'sine.inOut' }, 12.85);

  tl.set({}, {}, 13.77);
})();
