/**
 * motion.js — Movimiento profesional en toda la página, incluido contenido dinámico.
 *  1) Revelado por scroll (stagger) aplicado también a nodos creados después (MutationObserver).
 *  2) Spotlight que sigue al ratón, también en tarjetas renderizadas por filters.js.
 *  3) Transición de cambio de página (más lenta y suave).
 *  4) Parallax arriba→abajo.
 * Cada bloque va en try/catch para que un fallo no arrastre al resto.
 */
(function () {
  'use strict';
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;

  const REVEAL_SEL = '.section-title,.section-sub,.panel,.card-flip,.book-card,.kt-card,.kt-zone,.kt-feature,.kt-step,.tl-era,.universe-card,.game-card,.cta-banner,.stat,.route-card,.glossary-term-block,.result-card,.sg-block,.cine-wrap';
  const SPOT_SEL = '.card-flip,.kt-card,.universe-card,.book-card,.panel,.game-card,.kt-zone';

  let io = null;

  // ---------- Revelado ----------
  function observe(el) {
    if (!io) {
      io = new IntersectionObserver(entries => {
        entries.forEach(en => {
          if (!en.isIntersecting) return;
          const el = en.target;
          const sibs = el.parentElement ? Array.from(el.parentElement.children) : [];
          const idx = Math.max(0, sibs.indexOf(el));
          el.style.transitionDelay = Math.min(idx * 70, 350) + 'ms';
          el.classList.add('m-in');
          io.unobserve(el);
        });
      }, { threshold: 0.1, rootMargin: '0px 0px -6% 0px' });
    }
    io.observe(el);
  }
  function applyReveal(root) {
    try {
      const scope = root && root.querySelectorAll ? root : document;
      const els = scope.querySelectorAll(REVEAL_SEL);
      els.forEach(el => {
        if (el.dataset.mreveal) return;
        el.dataset.mreveal = '1';
        if (reduced) { el.classList.add('m-in'); return; }
        el.classList.add('m-reveal');
        observe(el);
      });
      if (root && root.matches && root.matches(REVEAL_SEL) && !root.dataset.mreveal) {
        root.dataset.mreveal = '1';
        if (reduced) root.classList.add('m-in');
        else { root.classList.add('m-reveal'); observe(root); }
      }
    } catch (e) { console.warn('reveal', e); }
  }

  // ---------- Spotlight ----------
  function applySpot(root) {
    try {
      const scope = root && root.querySelectorAll ? root : document;
      scope.querySelectorAll(SPOT_SEL).forEach(el => el.classList.add('spot'));
      if (root && root.matches && root.matches(SPOT_SEL)) root.classList.add('spot');
    } catch (e) { console.warn('spot', e); }
  }
  function initSpotlightListener() {
    if (reduced) return;
    document.addEventListener('mousemove', e => {
      const el = e.target.closest('.spot');
      if (!el) return;
      const r = el.getBoundingClientRect();
      el.style.setProperty('--mx', ((e.clientX - r.left) / r.width * 100) + '%');
      el.style.setProperty('--my', ((e.clientY - r.top) / r.height * 100) + '%');
    }, { passive: true });
  }

  // ---------- MutationObserver: nodos añadidos después (filters.js, etc.) ----------
  function initMutation() {
    if (typeof MutationObserver === 'undefined') return;
    const mo = new MutationObserver(muts => {
      muts.forEach(m => {
        m.addedNodes.forEach(n => {
          if (n.nodeType !== 1) return;
          applyReveal(n);
          applySpot(n);
        });
      });
    });
    mo.observe(document.body, { childList: true, subtree: true });
  }

  // ---------- Transición de página (más lenta) ----------
  function initPageTransition() {
    if (reduced) return;
    const overlay = document.createElement('div');
    overlay.id = 'pageTransition';
    document.body.appendChild(overlay);
    overlay.classList.add('pt-out');
    requestAnimationFrame(() => requestAnimationFrame(() => overlay.classList.remove('pt-out')));

    document.addEventListener('click', e => {
      const a = e.target.closest('a[href]');
      if (!a) return;
      const href = a.getAttribute('href');
      if (!href || href.startsWith('#')) return;
      if (a.target === '_blank' || a.hasAttribute('download')) return;
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button !== 0) return;
      let url; try { url = new URL(href, location.origin); } catch { return; }
      if (url.origin !== location.origin) return;
      e.preventDefault();
      overlay.classList.add('pt-out');
      setTimeout(() => { location.href = href; }, 480);
    });
  }

  // ---------- Parallax ----------
  function initParallax() {
    if (reduced) return;
    const fog = document.querySelector('.hero-layer--fog');
    const heroContent = document.querySelector('.hero-content');
    let tick = false;
    addEventListener('scroll', () => {
      if (tick) return; tick = true;
      requestAnimationFrame(() => {
        const y = window.scrollY;
        if (fog) fog.style.transform = `translate3d(0, ${y * 0.12}px, 0)`;
        if (heroContent && y < innerHeight) {
          heroContent.style.transform = `translateY(${y * 0.22}px)`;
          heroContent.style.opacity = String(Math.max(0, 1 - y / (innerHeight * 0.9)));
        }
        tick = false;
      });
    }, { passive: true });
  }

  function boot() {
    applyReveal(document);
    applySpot(document);
    initSpotlightListener();
    initMutation();
    initPageTransition();
    initParallax();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();