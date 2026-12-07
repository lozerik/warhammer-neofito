/**
 * glossary.js — Tooltips automáticos en cualquier página que no sea /glosario.
 * Detecta términos del glosario dentro del <main> y añade tooltips al pasar el cursor.
 */
(function () {
  'use strict';
  if (location.pathname.startsWith('/glosario')) return;
  let map = null, tooltip = null;

  async function load() {
    if (map) return map;
    try { map = await (await fetch('/glosario/api')).json(); } catch { map = {}; }
    return map;
  }

  function createTooltip() {
    tooltip = document.createElement('div');
    tooltip.className = 'glossary-tooltip';
    tooltip.id = 'glossary-tooltip';
    tooltip.hidden = true;
    document.body.appendChild(tooltip);
  }

  function show(t, anchor) {
    const universos = (t.universos || []).map(u => u.toUpperCase()).join(' / ');
    tooltip.innerHTML = `
      <div class="glossary-tooltip-head">
        <strong>${t.termino}</strong>
        <span class="glossary-tooltip-meta">${universos} · ${t.categoria || ''}</span>
      </div>
      <p>${t.definicion}</p>
      ${t.ver_tambien && t.ver_tambien.length ? `<div class="glossary-tooltip-see">Ver también: ${t.ver_tambien.join(', ')}</div>` : ''}
      <a href="/glosario/${t.slug}" class="glossary-tooltip-link">Ver ficha completa →</a>`;
    tooltip.hidden = false;
    const r = anchor.getBoundingClientRect();
    const tr = tooltip.getBoundingClientRect();
    let top = r.bottom + window.scrollY + 8;
    let left = r.left + window.scrollX + (r.width - tr.width) / 2;
    if (left < 8) left = 8;
    if (left + tr.width > window.innerWidth - 8) left = window.innerWidth - tr.width - 8;
    if (top + tr.height > window.innerHeight + window.scrollY - 8) top = r.top + window.scrollY - tr.height - 8;
    tooltip.style.top = top + 'px';
    tooltip.style.left = left + 'px';
  }
  function hide() { if (tooltip) tooltip.hidden = true; }

  function escR(s) { return s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }

  async function init() {
    createTooltip();
    const m = await load();
    if (!Object.keys(m).length) return;
    const sorted = Object.values(m).sort((a, b) => b.termino.length - a.termino.length);
    const target = document.querySelector('main');
    if (!target) return;

    const walker = document.createTreeWalker(target, NodeFilter.SHOW_TEXT, {
      acceptNode(n) {
        if (!n.parentElement) return NodeFilter.FILTER_REJECT;
        const tag = n.parentElement.tagName.toLowerCase();
        if (['script','style','code','pre','a','button','input','h1','h2'].includes(tag)) return NodeFilter.FILTER_REJECT;
        if (n.parentElement.closest('.glossary-term,.glossary-tooltip')) return NodeFilter.FILTER_REJECT;
        return NodeFilter.FILTER_ACCEPT;
      }
    });

    const nodes = [];
    while (walker.nextNode()) nodes.push(walker.currentNode);

    nodes.forEach(node => {
      sorted.forEach(t => {
        const re = new RegExp(`\\b${escR(t.termino)}\\b`, 'gi');
        if (!re.test(node.nodeValue)) return;
        const parts = node.nodeValue.split(re);
        if (parts.length <= 1) return;
        const frag = document.createDocumentFragment();
        parts.forEach((p, i) => {
          if (p) frag.appendChild(document.createTextNode(p));
          if (i < parts.length - 1) {
            const sp = document.createElement('span');
            sp.className = 'glossary-term';
            sp.tabIndex = 0;
            sp.textContent = t.termino;
            sp.style.borderBottom = '1px dotted currentColor';
            sp.style.cursor = 'pointer';
            sp.title = 'Clic para ver la ficha completa';
            sp.addEventListener('mouseenter', () => show(t, sp));
            sp.addEventListener('mouseleave', hide);
            sp.addEventListener('focus', () => show(t, sp));
            sp.addEventListener('blur', hide);
            sp.addEventListener('click', () => { location.href = '/glosario/' + t.slug; });
            sp.addEventListener('keydown', e => { if (e.key === 'Enter') location.href = '/glosario/' + t.slug; });
            frag.appendChild(sp);
          }
        });
        node.replaceWith(frag);
      });
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();