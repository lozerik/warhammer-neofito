/**
 * compare.js — Comparador de hasta 3 facciones (modal + tabla).
 * Adaptado al nuevo formato de /facciones/api ({results, total, facets}).
 */
(function () {
  'use strict';
  const tray = document.getElementById('compareTray'), items = document.getElementById('compareItems');
  const runBtn = document.getElementById('compareRun'), clearBtn = document.getElementById('compareClear');
  if (!tray || !items) return;
  const S = window.NeofitoStorage;

  function refresh() {
    const list = S.getCompareList();
    tray.hidden = list.length === 0;
    items.innerHTML = '';
    list.forEach(s => {
      const d = document.createElement('div'); d.className = 'compare-item';
      d.innerHTML = `<span>${s.replace(/-/g, ' ')}</span><button type="button" data-remove="${s}" aria-label="Quitar ${s}">✕</button>`;
      items.appendChild(d);
    });
    items.querySelectorAll('[data-remove]').forEach(b => b.addEventListener('click', () => {
      S.removeCompare(b.dataset.remove);
      document.dispatchEvent(new CustomEvent('neofito:compare-changed', { detail: { list: S.getCompareList() } }));
    }));
  }
  document.addEventListener('neofito:compare-changed', refresh);
  if (clearBtn) clearBtn.addEventListener('click', () => { S.clearCompare(); refresh(); });
  if (runBtn) runBtn.addEventListener('click', async () => {
    const slugs = S.getCompareList(); if (!slugs.length) return;
    try {
      const data = await (await fetch('/facciones/api')).json();
      const all = data.results || data;
      const facs = slugs.map(s => all.find(f => f.slug === s)).filter(Boolean);
      openModal(facs);
    } catch (e) { alert('No se han podido cargar las facciones.'); }
  });

  function openModal(facs) {
    const prev = document.getElementById('compareModal'); if (prev) prev.remove();
    const m = document.createElement('div'); m.id = 'compareModal'; m.className = 'modal-overlay';
    m.setAttribute('role', 'dialog'); m.setAttribute('aria-modal', 'true'); m.setAttribute('aria-label', 'Comparador de facciones');
    const rows = [
      { l: 'Universo', fn: f => f.universo === '40k' ? 'Warhammer 40K' : 'Age of Sigmar' },
      { l: 'Bando', fn: f => f.grupo || '—' },
      { l: 'Dificultad', fn: f => f.dificultad || '—' },
      { l: 'Estilo de juego', fn: f => f.estilo_juego || '—' },
      { l: 'Tono', fn: f => (f.tono || []).join(', ') || '—' },
    ].map(r => `<tr><th scope="row">${r.l}</th>${facs.map(f => `<td>${r.fn(f)}</td>`).join('')}</tr>`).join('');
    m.innerHTML = `<div class="modal"><div class="modal-header"><h2>Comparador</h2>
      <button type="button" class="modal-close" aria-label="Cerrar">✕</button></div>
      <div class="modal-body"><table class="compare-table">
        <thead><tr><th></th>${facs.map(f => `<th>${f.nombre}</th>`).join('')}</tr></thead>
        <tbody>${rows}</tbody></table></div></div>`;
    document.body.appendChild(m);
    m.querySelector('.modal-close').addEventListener('click', () => m.remove());
    m.addEventListener('click', e => { if (e.target === m) m.remove(); });
    document.addEventListener('keydown', function esc(e) { if (e.key === 'Escape') { m.remove(); document.removeEventListener('keydown', esc); } });
  }

  const st = document.createElement('style');
  st.textContent = `.modal-overlay{position:fixed;inset:0;background:rgba(0,0,0,.75);z-index:1000;display:flex;align-items:center;justify-content:center;padding:1rem}
.modal{background:#14141a;border:1px solid #2d2d38;border-radius:12px;max-width:900px;width:100%;max-height:90vh;overflow:auto}
.modal-header{display:flex;justify-content:space-between;padding:1rem 1.5rem;border-bottom:1px solid #2d2d38}
.modal-header h2{margin:0}.modal-close{background:transparent;border:none;color:#f4f1e8;font-size:1.4rem;cursor:pointer}
.modal-body{padding:1.5rem}.compare-table{width:100%;border-collapse:collapse;color:#d4cfbe}
.compare-table th,.compare-table td{padding:.75rem 1rem;border-bottom:1px solid #2d2d38;text-align:left;vertical-align:top}
.compare-table th[scope="row"]{color:#c8a24a;font-weight:600;width:20%}`;
  document.head.appendChild(st);
  refresh();
})();