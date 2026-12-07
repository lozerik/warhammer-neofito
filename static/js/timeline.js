/**
 * timeline.js — Pestañas de universos, colapso de eras, filtros por facción y toggle de spoilers.
 */
(function () {
  'use strict';

  const lines = document.querySelectorAll('.tl-line');
  const tabs = document.querySelectorAll('.tl-tab-btn');
  const facFilter = document.getElementById('tlFacFilter');
  const spoilerToggle = document.getElementById('tlHideSpoilers');

  // ===== Pestañas de universos =====
  tabs.forEach(tab => {
    tab.addEventListener('click', () => {
      const id = tab.dataset.line;
      tabs.forEach(t => {
        t.classList.toggle('is-active', t === tab);
        t.setAttribute('aria-selected', String(t === tab));
      });
      lines.forEach(l => l.classList.toggle('is-active', l.dataset.lineId === id));
    });
  });

  // ===== Colapso de eras =====
  document.querySelectorAll('.tl-era-head').forEach(head => {
    const toggle = () => {
      const era = head.closest('.tl-era');
      const events = era.querySelector('.tl-era-events');
      const expanded = head.getAttribute('aria-expanded') === 'true';
      head.setAttribute('aria-expanded', String(!expanded));
      events.hidden = expanded;
      const icon = head.querySelector('.tl-era-toggle');
      if (icon) icon.textContent = expanded ? '+' : '−';
    };
    head.addEventListener('click', toggle);
    head.addEventListener('keydown', e => {
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); toggle(); }
    });
  });

  // ===== Filtro por facción =====
  function applyFilters() {
    const fac = facFilter ? facFilter.value : '';
    const hideSpo = spoilerToggle ? spoilerToggle.checked : false;
    document.querySelectorAll('.tl-event').forEach(ev => {
      const facs = (ev.dataset.facciones || '').split(',').filter(Boolean);
      const spoiler = ev.dataset.spoiler === 'true';
      const matchFac = !fac || facs.includes(fac);
      const matchSpoiler = !hideSpo || !spoiler;
      ev.hidden = !(matchFac && matchSpoiler);
    });
    // Ocultar eras sin eventos visibles
    document.querySelectorAll('.tl-era').forEach(era => {
      const visibles = era.querySelectorAll('.tl-event:not([hidden])').length;
      era.style.display = visibles === 0 ? 'none' : '';
    });
  }
  if (facFilter) facFilter.addEventListener('change', applyFilters);
  if (spoilerToggle) spoilerToggle.addEventListener('change', applyFilters);
})();