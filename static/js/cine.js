/**
 * cine.js — Cinemática procedural en canvas (sin descargas ni copyright).
 * Expone window.NeofitoCine.mount(canvas) para montarla dinámicamente (respaldo de video.js).
 */
(function () {
  'use strict';
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;

  function mountCine(cv) {
    const ctx = cv.getContext('2d');
    const title = cv.dataset.cineTitle || 'WARHAMMER';
    let W = 0, H = 0, dpr = 1, stars = [], embers = [];
    const t0 = performance.now();

    function resize() {
      dpr = Math.min(devicePixelRatio || 1, 2);
      const r = cv.getBoundingClientRect();
      W = r.width || 640; H = r.height || 274;
      cv.width = W * dpr; cv.height = H * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      stars = Array.from({ length: 90 }, () => ({ x: Math.random()*W, y: Math.random()*H, r: Math.random()*1.2+.3, tw: Math.random()*6.28 }));
      embers = Array.from({ length: 26 }, () => ({ x: Math.random()*W, y: Math.random()*H, vy: -(.3+Math.random()*.8), r: .6+Math.random()*1.4, l: Math.random()*300 }));
    }

    function frame(now) {
      const t = (now - t0) / 1000;
      const cycle = t % 9;
      ctx.clearRect(0, 0, W, H);
      const g = ctx.createLinearGradient(0, 0, 0, H);
      g.addColorStop(0, '#07070d'); g.addColorStop(1, '#0d0d15');
      ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
      stars.forEach(s => {
        const tw = .5 + .5 * Math.sin(t * 2 + s.tw);
        ctx.fillStyle = 'rgba(244,241,232,' + (.35 * tw) + ')';
        ctx.beginPath(); ctx.arc(s.x, s.y, s.r, 0, 6.283); ctx.fill();
      });
      embers.forEach(e => {
        e.y += e.vy; e.l++;
        if (e.y < -5) { e.y = H + 5; e.l = 0; }
        const a = .4 * (1 - e.l / 400);
        ctx.fillStyle = 'hsla(40,85%,60%,' + Math.max(0, a) + ')';
        ctx.beginPath(); ctx.arc(e.x, e.y, e.r, 0, 6.283); ctx.fill();
      });
      const inK = Math.min(1, cycle / 1.4);
      const outK = cycle > 7 ? Math.max(0, 1 - (cycle - 7) / 1.2) : 1;
      ctx.save();
      ctx.globalAlpha = inK * outK;
      ctx.fillStyle = '#c8a24a';
      ctx.font = '700 ' + Math.max(20, W * 0.05) + 'px Cinzel, serif';
      ctx.textAlign = 'center';
      ctx.shadowColor = 'rgba(200,162,74,.6)'; ctx.shadowBlur = 24;
      ctx.fillText(title, W / 2, H / 2);
      ctx.shadowBlur = 0;
      ctx.fillStyle = 'rgba(244,241,232,.75)';
      ctx.font = '400 ' + Math.max(11, W * 0.016) + 'px Inter, sans-serif';
      ctx.fillText('GUÍA DEL NEÓFITO · CINEMÁTICA GENERADA EN TU NAVEGADOR', W / 2, H / 2 + W * 0.045);
      ctx.restore();
      const flash = Math.max(0, 1 - Math.abs(cycle - 4.5) / .25);
      if (flash > 0) { ctx.fillStyle = 'rgba(200,162,74,' + (flash * .12) + ')'; ctx.fillRect(0, 0, W, H); }
      ctx.fillStyle = 'rgba(0,0,0,.12)';
      for (let y = 0; y < H; y += 4) ctx.fillRect(0, y, W, 1);
      if (!reduced) requestAnimationFrame(frame);
    }

    resize();
    addEventListener('resize', resize, { passive: true });
    if (reduced) frame(t0); else requestAnimationFrame(frame);
  }

  window.NeofitoCine = { mount: mountCine };
  document.querySelectorAll('canvas.cine-canvas').forEach(mountCine);
})();