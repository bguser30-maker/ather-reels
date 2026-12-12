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
  tl.to('#sB', { scale: 1.055, duration: 1.25, ease: 'sine.inOut' }, 2.67);

  tl.fromTo('#dotA', { autoAlpha: 0, scale: 0.9 },
    { autoAlpha: 1, scale: 1, duration: 0.75, ease: 'power2.out' }, 2.17);

  tl.fromTo('#bSpark', { autoAlpha: 0, scale: 0.3, rotation: -30 },
    { autoAlpha: 1, scale: 1, rotation: 0, duration: 0.45, ease: 'back.out(1.7)' }, 2.42);
  ring('#bSpark .r1', 2.46);
  // muted second ripple: ring('#bSpark .r2', 2.68);
  tl.to('#bSpark', { scale: 1.1, duration: 0.7, ease: 'sine.inOut', yoyo: true, repeat: 1 }, 2.95);

  tl.fromTo('.wordshadow', { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.4, ease: 'power2.out' }, 2.4);
  typeIn('#bWord .ch', 2.48, 0.055, 0.09);

  tl.set('#sB', { autoAlpha: 0 }, 3.93);

  /* ============ C · chat (3.93 – 6.9) ============ */
  tl.set('#sC', { autoAlpha: 1, scale: 1.07 }, 3.93);
  impact(3.93, 5);
  tl.to('#sC', { scale: 1.0, duration: 0.5, ease: 'power3.out' }, 3.93);
  tl.to('#sC', { scale: 1.035, duration: 2.4, ease: 'sine.inOut' }, 4.43);

  tl.fromTo('.greet', { autoAlpha: 0, y: 14 }, { autoAlpha: 1, y: 0, duration: 0.3, ease: 'power2.out' }, 3.97);
  ring('#cSpark .r1', 3.99);
  // muted second ripple: ring('#cSpark .r2', 4.2);

  tl.set('#cAsk', { clipPath: 'inset(0% 100% 0% 0%)' }, 3.93);
  tl.fromTo('#cAsk', { clipPath: 'inset(0% 100% 0% 0%)', autoAlpha: 1 },
    { clipPath: 'inset(0% 0% 0% 0%)', duration: 0.62, ease: 'none' }, 4.06);

  tl.fromTo('#cInput', { autoAlpha: 0, y: 30 },
    { autoAlpha: 1, y: 0, duration: 0.42, ease: 'power3.out' }, 4.32);
  tl.fromTo('.chip', { autoAlpha: 0, y: 16 },
    { autoAlpha: 1, y: 0, duration: 0.3, stagger: 0.05, ease: 'power2.out' }, 4.66);

  tl.fromTo('#cDoc', { autoAlpha: 0, scale: 0.3, y: -34, rotation: -14 },
    { autoAlpha: 1, scale: 1, y: 0, rotation: 0, duration: 0.42, ease: 'back.out(2.2)' }, 4.98);
  tl.to('#cDoc', { y: -9, rotation: 5, duration: 0.16, ease: 'sine.inOut', yoyo: true, repeat: 1 }, 5.2);

  // composer morphs into the glowing action
  tl.to('#cBase', { autoAlpha: 0, duration: 0.18, ease: 'power1.out' }, 5.5);
  tl.to('#cDoc', { autoAlpha: 0, y: 16, scale: 0.7, duration: 0.2, ease: 'power2.in' }, 5.5);
  tl.fromTo('#cGlow', { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.22, ease: 'power2.out' }, 5.52);
  tl.to('#cGlow', { boxShadow: '0 0 96px 18px rgba(43,78,255,.95),inset 0 0 0 1px rgba(255,255,255,.5)', duration: 0.34, ease: 'sine.inOut', yoyo: true, repeat: 2 }, 5.72);
  tl.to('#cGlow', { scale: 1.02, duration: 0.24, ease: 'sine.inOut', yoyo: true, repeat: 3 }, 5.7);

  tl.set('#sC', { autoAlpha: 0 }, 6.9);

  /* ============ D · working pill (6.9 – 8.2) ============ */
  tl.set('#sD', { autoAlpha: 1, scale: 1.08 }, 6.9);
  impact(6.9, 5);
  tl.to('#sD', { scale: 1.0, duration: 0.45, ease: 'power3.out' }, 6.9);
  tl.to('#sD', { scale: 1.025, duration: 0.85, ease: 'sine.inOut' }, 7.35);

  tl.fromTo('.glowbg', { autoAlpha: 0, scale: 0.72 },
    { autoAlpha: 1, scale: 1, duration: 0.45, ease: 'power2.out' }, 6.92);
  tl.fromTo('#dPill', { autoAlpha: 0, scale: 0.7, y: 14 },
    { autoAlpha: 1, scale: 1, y: 0, duration: 0.44, ease: 'back.out(1.7)' }, 6.96);
  tl.fromTo('.spinner', { rotation: 0 }, { rotation: 360, duration: 0.9, ease: 'none', repeat: -1 }, 6.96);
  tl.to('#dPill', { scale: 1.045, duration: 0.32, ease: 'sine.inOut', yoyo: true, repeat: 3 }, 7.2);
  tl.to('#dPill', { boxShadow: '0 0 104px 22px rgba(43,78,255,.85),inset 0 0 0 1.5px rgba(255,255,255,.45)', duration: 0.5, ease: 'sine.inOut', yoyo: true, repeat: 1 }, 7.15);

  tl.set('#sD', { autoAlpha: 0 }, 8.2);

  /* ============ E · document panel (8.2 – 11.8) ============ */
  tl.set('#sE', { autoAlpha: 1, scale: 1.035 }, 8.2);
  impact(8.2, 3);
  tl.to('#sE', { scale: 1.0, duration: 0.4, ease: 'power3.out' }, 8.2);
  tl.to('#sE', { scale: 1.02, duration: 3.0, ease: 'sine.inOut' }, 8.6);

  tl.fromTo('#eDoc', { autoAlpha: 0, y: 90, scale: 0.9 },
    { autoAlpha: 1, y: 0, scale: 1, duration: 0.5, ease: 'power3.out' }, 8.22);
  tl.fromTo('#eDocInner', { y: 0 }, { y: -430, duration: 2.5, ease: 'none' }, 8.6);

  // collapse into the endcard
  tl.to('#eDoc', { scale: 0.04, y: -24, autoAlpha: 0, duration: 0.3, ease: 'power3.in' }, 11.46);
  tl.set('#sE', { autoAlpha: 0 }, 11.8);

  /* ============ F · endcard (11.78 – 13.77) ============ */
  tl.set('#sF', { autoAlpha: 1 }, 11.78);
  tl.fromTo('#fBloom', { autoAlpha: 0, scale: 0.3 },
    { autoAlpha: 1, scale: 1, duration: 0.3, ease: 'power2.out' }, 11.8);
  tl.to('#fBloom', { autoAlpha: 0, scale: 1.5, duration: 0.8, ease: 'power2.out' }, 12.1);

  tl.fromTo('#fSpark', { autoAlpha: 0, scale: 0.15, rotation: -40 },
    { autoAlpha: 1, scale: 1.55, rotation: 0, duration: 0.34, ease: 'power3.out' }, 11.8);
  tl.to('#fSpark', { scale: 1.0, duration: 0.5, ease: 'power2.inOut' }, 12.14);
  ring('#fSpark .r1', 11.86);
  ring('#fSpark .r2', 12.06);

  typeIn('#fWord .ch', 12.2, 0.07, 0.11);
  tl.to('.end-lock', { scale: 1.04, duration: 1.15, ease: 'sine.inOut' }, 12.55);

  tl.set({}, {}, 13.77);
})();
