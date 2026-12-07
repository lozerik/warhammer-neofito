/**
 * ambient.js — Ambiente global (canvas OVERLAY con blend screen, visible en toda
 * la página), banner de disclaimer y activación de facades de video.
 * Se pausa con la pestaña oculta y se desactiva con prefers-reduced-motion.
 */
(function () {
  'use strict';

  // ---------- Banner disclaimer ----------
  (function disclaimer() {
    const KEY = 'neofito_disclaimer_ok';
    const bar = document.getElementById('disclaimerBar');
    if (!bar) return;
    let ok = false;
    try { ok = localStorage.getItem(KEY) === '1'; } catch (e) {}
    bar.hidden = ok;
    if (ok) return;
    bar.querySelector('[data-accept]').addEventListener('click', () => {
      try { localStorage.setItem(KEY, '1'); } catch (e) {}
      bar.hidden = true;
    });
  })();

  // ---------- Facades de video YouTube (lazy) ----------
  document.querySelectorAll('.video-facade[data-yt]').forEach(f => {
    f.addEventListener('click', () => {
      const id = f.dataset.yt;
      const iframe = document.createElement('iframe');
      iframe.src = `https://www.youtube-nocookie.com/embed/${id}?autoplay=1&rel=0`;
      iframe.title = f.getAttribute('aria-label') || 'Video';
      iframe.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture';
      iframe.allowFullscreen = true;
      iframe.loading = 'lazy';
      f.replaceWith(iframe);
    });
  });

  // ---------- Canvas ambiental (overlay) ----------
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let canvas = document.getElementById('ambientCanvas');
  if (!canvas) {
    canvas = document.createElement('canvas');
    canvas.id = 'ambientCanvas';
    document.body.appendChild(canvas);
  }
  if (reduced) { canvas.style.display = 'none'; return; }

  const ctx = canvas.getContext('2d');
  let W = 0, H = 0, dpr = 1;
  let stars = [], embers = [];
  let raf = null, running = true, scrollY = window.scrollY;

  function resize() {
    dpr = Math.min(devicePixelRatio || 1, 2);
    W = innerWidth; H = innerHeight;
    canvas.width = W * dpr; canvas.height = H * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    seed();
  }
    function seed() {
    stars = Array.from({ length: Math.min(160, Math.floor(W * H / 9000)) }, () => ({
      x: Math.random() * W, y: Math.random() * H,
      r: Math.random() * 1.3 + .4, tw: Math.random() * Math.PI * 2,
      sp: .5 + Math.random() * 1.6, depth: .15 + Math.random() * .55
    }));
    embers = Array.from({ length: Math.min(60, Math.floor(W / 26)) }, () => newEmber(true));
    fog = Array.from({ length: 5 }, (_, i) => ({
      x: Math.random() * W, y: H * (.15 + .18 * i),
      r: 220 + Math.random() * 260, vx: (Math.random() - .5) * .16,
      hue: i % 2 ? 45 : 210, a: .05 + Math.random() * .05
    }));
  }
  function newEmber(anywhere) {
    return {
      x: Math.random() * W, y: anywhere ? Math.random() * H : H + 10,
      vx: (Math.random() - .5) * .3, vy: -(.25 + Math.random() * .7),
      r: .6 + Math.random() * 1.5, life: 0, max: 320 + Math.random() * 320,
      hue: Math.random() < .75 ? 42 : 18
    };
  }

  function draw(t) {
    ctx.clearRect(0, 0, W, H);
        // Niebla ambiental (deriva lenta, se ve en toda la página)
    fog.forEach(f => {
      f.x += f.vx;
      if (f.x < -f.r) f.x = W + f.r;
      if (f.x > W + f.r) f.x = -f.r;
      const y = (f.y - scrollY * .05 + H) % H;
      const g = ctx.createRadialGradient(f.x, y, 0, f.x, y, f.r);
      g.addColorStop(0, `hsla(${f.hue},60%,55%,${f.a})`);
      g.addColorStop(1, 'transparent');
      ctx.fillStyle = g;
      ctx.beginPath(); ctx.arc(f.x, y, f.r, 0, Math.PI * 2); ctx.fill();
    });
    // Estrellas con parpadeo y parallax de scroll
    stars.forEach(s => {
      const tw = .5 + .5 * Math.sin(t / 700 * s.sp + s.tw);
      const y = (s.y - scrollY * s.depth * .12 + H * 2) % H;
      ctx.fillStyle = `rgba(244,241,232,${.45 * tw})`;
      ctx.beginPath(); ctx.arc(s.x, y, s.r, 0, Math.PI * 2); ctx.fill();
    });
    // Brasas ascendentes
    embers.forEach((e, i) => {
      e.x += e.vx; e.y += e.vy; e.life++;
      const k = e.life / e.max;
      const fade = k < .1 ? k / .1 : k > .8 ? (1 - k) / .2 : 1;
      ctx.fillStyle = `hsla(${e.hue},85%,60%,${.6 * fade})`;
      ctx.shadowColor = `hsla(${e.hue},85%,55%,${.6 * fade})`;
      ctx.shadowBlur = 8;
      ctx.beginPath(); ctx.arc(e.x, e.y, e.r, 0, Math.PI * 2); ctx.fill();
      ctx.shadowBlur = 0;
      if (e.y < -10 || e.life > e.max) embers[i] = newEmber(false);
    });
  }
  function loop(t) { if (!running) return; draw(t); raf = requestAnimationFrame(loop); }
  function start() { if (!raf && running) raf = requestAnimationFrame(loop); }
  function stop() { if (raf) { cancelAnimationFrame(raf); raf = null; } }

  addEventListener('resize', resize, { passive: true });
  addEventListener('scroll', () => { scrollY = window.scrollY; }, { passive: true });
  document.addEventListener('visibilitychange', () => {
    running = !document.hidden;
    running ? start() : stop();
  });

  resize();
  start();
})();