/* Spotify-style kinetic reel — 8.9s · deterministic paused timeline */
(function () {
  const tl = window.__timelines['ather-desk-reel'];
  const OUT = 60; // fps (documentation only; renderer drives by seconds)

  /* ambient bloom life (runs whole piece) */
  tl.fromTo('.b1', { x: 0, y: 0, scale: 1 }, { x: 40, y: 24, scale: 1.08, duration: 8.9, ease: 'sine.inOut' }, 0);
  tl.fromTo('.b2', { x: 0, y: 0, scale: 1 }, { x: -50, y: 30, scale: 1.12, duration: 8.9, ease: 'sine.inOut' }, 0);
  tl.fromTo('.b3', { x: 0, y: 0, scale: 1 }, { x: 30, y: -40, scale: 1.06, duration: 8.9, ease: 'sine.inOut' }, 0);

  /* ============ A · Purity of Motion (0 – 1.15) ============ */
  tl.set('#sA', { autoAlpha: 1 }, 0);
  tl.fromTo('#pLogo', { autoAlpha: 0, scale: 0.8 }, { autoAlpha: 1, scale: 1, duration: 0.45, ease: 'power3.out' }, 0.1);
  tl.fromTo('.purity-word', { autoAlpha: 0, x: -18 }, { autoAlpha: 1, x: 0, duration: 0.5, ease: 'power3.out' }, 0.34);
  tl.fromTo('#pCaret', { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.12 }, 0.62);
  tl.to('#pCaret', { autoAlpha: 0, duration: 0.12 }, 0.78);
  tl.to('#pCaret', { autoAlpha: 1, duration: 0.12 }, 0.96);
  // exit: push past camera into the iris
  tl.to('#sA', { scale: 1.14, autoAlpha: 0, duration: 0.3, ease: 'power2.in' }, 1.05);

  /* ============ B · artist iris (1.15 – 2.05) ============ */
  tl.set('#sB', { autoAlpha: 1 }, 1.1);
  tl.fromTo('#iris', { autoAlpha: 0, scale: 0.28 }, { autoAlpha: 1, scale: 1, duration: 0.55, ease: 'power3.out' }, 1.12);
  tl.fromTo('#irisName', { autoAlpha: 0, y: 12 }, { autoAlpha: 1, y: 0, duration: 0.35, ease: 'power2.out' }, 1.5);
  // breathe
  tl.to('#iris', { boxShadow: '0 0 0 10px rgba(30,215,96,.08),0 0 110px rgba(30,215,96,.8),inset 0 0 60px rgba(0,0,0,.7)', duration: 0.55, ease: 'sine.inOut' }, 1.45);
  // exit
  tl.to('#sB', { scale: 1.22, autoAlpha: 0, duration: 0.3, ease: 'power2.in' }, 1.98);

  /* ============ C · Global Sound (2.05 – 3.05) ============ */
  tl.set('#sC', { autoAlpha: 1 }, 2.02);
  tl.fromTo('#cHead', { autoAlpha: 0, y: 20 }, { autoAlpha: 1, y: 0, duration: 0.36, ease: 'power3.out' }, 2.05);
  tl.fromTo('.artist', { autoAlpha: 0, y: 26, scale: 0.9 }, { autoAlpha: 1, y: 0, scale: 1, duration: 0.45, stagger: 0.09, ease: 'power3.out' }, 2.28);
  tl.to('#sC', { scale: 1.06, autoAlpha: 0, duration: 0.28, ease: 'power2.in' }, 2.98);

  /* ============ D · Global Immersion + cards (3.05 – 4.45) ============ */
  tl.set('#sD', { autoAlpha: 1 }, 3.02);
  tl.fromTo('#dHead', { autoAlpha: 0, y: 22 }, { autoAlpha: 1, y: 0, duration: 0.36, ease: 'power3.out' }, 3.05);
  tl.fromTo('#dBody', { autoAlpha: 0, y: 16 }, { autoAlpha: 1, y: 0, duration: 0.4, ease: 'power2.out' }, 3.16);
  tl.fromTo('#dPill', { autoAlpha: 0, y: 14 }, { autoAlpha: 1, y: 0, duration: 0.34, ease: 'power2.out' }, 3.34);
  tl.fromTo('.card', { autoAlpha: 0, x: -26 }, { autoAlpha: 1, x: 0, duration: 0.4, stagger: 0.1, ease: 'power3.out' }, 3.5);
  // exit upward
  tl.to('.imm, .cards', { y: -40, autoAlpha: 0, duration: 0.3, ease: 'power2.in' }, 4.32);
  tl.set('#sD', { autoAlpha: 0 }, 4.66);

  /* ============ E · chips + More than just audio (4.45 – 5.75) ============ */
  tl.set('#sE', { autoAlpha: 1 }, 4.42);
  tl.fromTo('.chip', { autoAlpha: 0, y: 14 }, { autoAlpha: 1, y: 0, duration: 0.3, stagger: 0.07, ease: 'power2.out' }, 4.46);
  tl.to('#chips', { autoAlpha: 0, y: -12, duration: 0.2, ease: 'power2.in' }, 4.9);
  tl.fromTo('#more', { autoAlpha: 0, scale: 0.72 }, { autoAlpha: 1, scale: 1, duration: 0.46, ease: 'power3.out' }, 5.0);
  tl.to('#sE', { autoAlpha: 0, scale: 1.08, duration: 0.26, ease: 'power2.in' }, 5.55);

  /* ============ F · It's an experience (5.75 – 6.95) ============ */
  tl.set('#sF', { autoAlpha: 1 }, 5.72);
  tl.fromTo('#exp', { autoAlpha: 0, scale: 0.74 }, { autoAlpha: 1, scale: 1, duration: 0.5, ease: 'power3.out' }, 5.75);
  tl.to('#sF', { autoAlpha: 0, scale: 1.14, duration: 0.28, ease: 'power2.in' }, 6.82);

  /* ============ G · Spotify endcard (6.95 – 8.9) ============ */
  tl.set('#sG', { autoAlpha: 1 }, 6.92);
  tl.fromTo('#endLogo', { autoAlpha: 0, scale: 0.8 }, { autoAlpha: 1, scale: 1, duration: 0.4, ease: 'power3.out' }, 6.95);
  tl.fromTo('#endWord', { autoAlpha: 0, x: -16 }, { autoAlpha: 1, x: 0, duration: 0.45, ease: 'power3.out' }, 7.05);
  tl.to('#sG', { scale: 1.03, duration: 1.85, ease: 'none' }, 7.05);

  tl.set({}, {}, 8.9);
})();
