/**
 * filters.js v2 — Faceted search profesional para Facciones y Libros.
 *
 * Características:
 *  - Panel de facetas con contadores en vivo (cada faceta cuenta aplicando el
 *    resto de filtros, comportamiento estándar de faceted search).
 *  - Chips de filtros activos con eliminación individual y "Limpiar todo".
 *  - Búsqueda con debounce y resaltado insensible a mayúsculas Y tildes.
 *  - Ordenación cliente (relevancia / nombre / dificultad o autor).
 *  - Vista grid/lista (facciones), skeletons de carga y paginación "Mostrar más".
 *  - Sincronización bidireccional con la URL (compartible y restaurable).
 *  - Accesible: fieldset/legend, aria-live en el contador, aria-pressed en vistas.
 */
(function () {
  'use strict';

  const grid = document.getElementById('factionGrid') || document.getElementById('bookGrid');
  const facetsBox = document.getElementById('facetsContainer');
  const countEl = document.getElementById('filterCount');
  const chipsBox = document.getElementById('activeChips');
  const qInput = document.getElementById('filterQ');
  const sortSel = document.getElementById('sortSelect');
  const clearBtn = document.getElementById('filterClear');
  const loadMore = document.getElementById('loadMore');
  const sidebar = document.getElementById('filtersSidebar');
  const toggleBtn = document.getElementById('filtersToggle');
  if (!grid || !facetsBox) return;

  const MODE = grid.id === 'factionGrid' ? 'facciones' : 'libros';
  const ENDPOINT = MODE === 'facciones' ? '/facciones/api' : '/libros/api';
  const PAGE = 12;
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let META = {};
  try { META = JSON.parse((document.getElementById('filterMeta') || {}).textContent || '{}'); } catch (e) {}

  // ---------- Configuración de facetas por modo ----------
  const CONFIG = MODE === 'facciones' ? {
    facets: [
      { key: 'universo', label: 'Universo', type: 'single',
        fixed: [{ v: '40k', l: 'Warhammer 40K' }, { v: 'aos', l: 'Age of Sigmar' }] },
      { key: 'grupo', label: 'Bando', type: 'single' },
      { key: 'dificultad', label: 'Dificultad', type: 'single',
        fixed: [{ v: 'principiante', l: 'Principiante' }, { v: 'medio', l: 'Intermedio' }, { v: 'avanzado', l: 'Avanzado' }] },
      { key: 'estilo', label: 'Estilo de juego', type: 'multi' },
      { key: 'tono', label: 'Tono', type: 'multi' },
    ],
  } : {
    facets: [
      { key: 'universo', label: 'Universo', type: 'single',
        fixed: [{ v: '40k', l: '40K' }, { v: 'aos', l: 'AoS' }, { v: 'heresy', l: 'Herejía' }, { v: 'fantasy', l: 'Fantasy' }] },
      { key: 'faccion', label: 'Facción', type: 'single' },
      { key: 'saga', label: 'Saga', type: 'single' },
      { key: 'nivel', label: 'Nivel', type: 'single',
        fixed: [{ v: 'novato', l: 'Novato' }, { v: 'intermedio', l: 'Intermedio' }, { v: 'veterano', l: 'Veterano' }] },
    ],
  };

  // ---------- Estado ----------
  const state = { q: '', sort: '', view: 'grid', facets: {} };
  CONFIG.facets.forEach(f => state.facets[f.key] = f.type === 'multi' ? [] : null);
  let allResults = [], rendered = 0, lastFacets = {};

  // ---------- Utilidades ----------
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const cap = s => s ? s.charAt(0).toUpperCase() + s.slice(1) : s;
  const VOW = { a:'aáàäâ', e:'eéèëê', i:'iíìïî', o:'oóòöô', u:'uúùüû' };
  function tildeRegex(q) {
    return new RegExp(q.split('').map(ch => {
      const l = ch.toLowerCase();
      for (const k in VOW) if (VOW[k].includes(l)) return `[${VOW[k]}${VOW[k].toUpperCase()}]`;
      return ch.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    }).join(''), 'gi');
  }
  function hl(text) {
    const safe = esc(text);
    if (!state.q) return safe;
    return safe.replace(tildeRegex(esc(state.q).replace(/&amp;/g,'&')), m => `<mark>${m}</mark>`);
  }
  function labelFor(key, v) {
    if (key === 'grupo') return (META.grupoLabels || {})[v] || cap(v);
    if (key === 'estilo') return (META.estiloLabels || {})[v] || cap(v);
    if (key === 'faccion') return (META.faccionLabels || {})[v] || cap(v.replace(/-/g, ' '));
    if (key === 'dificultad') return v === 'medio' ? 'Intermedio' : cap(v);
    return cap(v);
  }
  const diffOrder = { principiante: 0, medio: 1, avanzado: 2 };

  // ---------- URL <-> estado ----------
  function stateToParams() {
    const p = new URLSearchParams();
    if (state.q) p.set('q', state.q);
    if (state.sort) p.set('sort', state.sort);
    CONFIG.facets.forEach(f => {
      const v = state.facets[f.key];
      if (f.type === 'multi') v.forEach(x => p.append(f.key, x));
      else if (v) p.set(f.key, v);
    });
    return p;
  }
  function paramsToState(p) {
    state.q = p.get('q') || '';
    state.sort = p.get('sort') || '';
    CONFIG.facets.forEach(f => {
      if (f.type === 'multi') state.facets[f.key] = p.getAll(f.key);
      else state.facets[f.key] = p.get(f.key);
    });
    if (qInput) qInput.value = state.q;
    if (sortSel) sortSel.value = state.sort;
  }
  function syncUrl() {
    const qs = stateToParams().toString();
    history.replaceState(null, '', location.pathname + (qs ? '?' + qs : ''));
  }

  // ---------- Render de facetas ----------
  function renderFacets() {
    facetsBox.innerHTML = '';
    CONFIG.facets.forEach(f => {
      const counts = lastFacets[f.key] || {};
      let options;
      if (f.fixed) options = f.fixed.map(o => ({ ...o, count: counts[o.v] || 0 }));
      else options = Object.keys(counts).sort().map(v => ({ v, l: labelFor(f.key, v), count: counts[v] }));
      if (!options.length) return;

      const fs = document.createElement('fieldset');
      fs.className = 'facet';
      fs.innerHTML = `<legend>${esc(f.label)}</legend>`;
      options.forEach(o => {
        const active = f.type === 'multi' ? state.facets[f.key].includes(o.v) : state.facets[f.key] === o.v;
        const disabled = !o.count && !active;
        const lab = document.createElement('label');
        lab.className = 'facet-option' + (disabled ? ' is-disabled' : '') + (active ? ' is-active' : '');
        lab.innerHTML = `<input type="checkbox" data-facet="${f.key}" value="${esc(o.v)}" ${active ? 'checked' : ''} ${disabled ? 'disabled' : ''}>
          <span class="facet-label">${esc(o.l)}</span><span class="facet-count">${o.count}</span>`;
        fs.appendChild(lab);
      });
      facetsBox.appendChild(fs);
    });

    facetsBox.querySelectorAll('input[data-facet]').forEach(inp => {
      inp.addEventListener('change', () => {
        const key = inp.dataset.facet;
        const conf = CONFIG.facets.find(c => c.key === key);
        if (conf.type === 'multi') {
          const arr = state.facets[key];
          if (inp.checked) { if (!arr.includes(inp.value)) arr.push(inp.value); }
          else state.facets[key] = arr.filter(x => x !== inp.value);
        } else {
          state.facets[key] = inp.checked ? inp.value : null;
          if (inp.checked) {
            facetsBox.querySelectorAll(`input[data-facet="${key}"]`).forEach(o => { if (o !== inp) o.checked = false; });
          }
        }
        refresh();
      });
    });
  }

  // ---------- Chips activos ----------
  function renderChips() {
    chipsBox.innerHTML = '';
    const add = (label, onRemove) => {
      const c = document.createElement('span');
      c.className = 'chip';
      c.innerHTML = `${esc(label)} <button type="button" aria-label="Quitar filtro ${esc(label)}">✕</button>`;
      c.querySelector('button').addEventListener('click', onRemove);
      chipsBox.appendChild(c);
    };
    if (state.q) add(`“${state.q}”`, () => { state.q = ''; if (qInput) qInput.value = ''; refresh(); });
    CONFIG.facets.forEach(f => {
      const v = state.facets[f.key];
      if (f.type === 'multi') v.forEach(x => add(labelFor(f.key, x), () => { state.facets[f.key] = v.filter(y => y !== x); refresh(); }));
      else if (v) add(labelFor(f.key, v), () => { state.facets[f.key] = null; refresh(); });
    });
    chipsBox.style.display = chipsBox.children.length ? 'flex' : 'none';
  }

  // ---------- Render de resultados ----------
  function skeleton(n) {
    grid.innerHTML = Array.from({ length: n }, () => '<div class="skeleton-card" aria-hidden="true"></div>').join('');
  }
  function sortResults(list) {
    if (state.sort === 'nombre') return [...list].sort((a, b) => (a.nombre || a.titulo || '').localeCompare(b.nombre || b.titulo || '', 'es'));
    if (state.sort === 'autor') return [...list].sort((a, b) => (a.autor || '').localeCompare(b.autor || '', 'es'));
    if (state.sort === 'dificultad') return [...list].sort((a, b) => (diffOrder[a.dificultad] ?? 9) - (diffOrder[b.dificultad] ?? 9));
    return list;
  }
  function factionCard(f) {
    const accent = (f.color && f.color.accent) || '#c8a24a';
    const dCls = f.dificultad === 'principiante' ? 'easy' : f.dificultad === 'avanzado' ? 'hard' : 'medium';
    const dLbl = f.dificultad === 'medio' ? 'Intermedio' : cap(f.dificultad);
    const uLbl = f.universo === '40k' ? 'Warhammer 40K' : 'Age of Sigmar';
    return `<article class="card-flip" data-faction="${esc(f.slug)}" style="--accent:${accent}">
      <div class="card-flip-inner">
        <div class="card-face card-front">
          <div class="card-banner" aria-hidden="true"></div>
          <h3 class="card-title">${hl(f.nombre)}</h3>
          <p class="card-motto">${hl(f.lema || '')}</p>
          <div class="card-meta"><span class="badge badge--${f.universo}">${uLbl}</span><span class="badge badge--${dCls}">${dLbl}</span></div>
          <p class="card-hint" aria-hidden="true">Pasa el cursor para ver más</p>
        </div>
        <div class="card-face card-back">
          <p class="card-lore">${esc((f.estilo_juego || '').slice(0, 180))}</p>
          <div class="card-actions">
            <a href="/facciones/${esc(f.slug)}" class="btn btn-primary">Ver ficha</a>
            <button class="btn-fav" data-fav="${esc(f.slug)}" aria-pressed="false" aria-label="Marcar como favorita"><span aria-hidden="true">★</span></button>
            <button class="btn-compare" data-compare="${esc(f.slug)}" aria-pressed="false" aria-label="Añadir al comparador">⇄ Comparar</button>
          </div>
        </div>
      </div></article>`;
  }
  function bookCard(b) {
    const uCls = b.universo === '40k' ? '40k' : b.universo === 'aos' ? 'aos' : b.universo === 'heresy' ? 'heresy' : 'fantasy';
    return `<article class="book-card" data-book="${esc(b.slug)}">
      <div class="book-cover" aria-hidden="true"><span>${esc((b.titulo || '?')[0])}</span></div>
      <div class="book-body">
        <h3 class="book-title">${hl(b.titulo)}</h3>
        <p class="book-author">${hl(b.autor || '')}</p>
        <p class="book-saga">${esc(b.saga || '')}</p>
        <div class="card-meta"><span class="badge badge--${uCls}">${esc(cap(b.universo))}</span><span class="badge badge--level">Nivel: ${esc(cap(b.nivel))}</span></div>
        <div class="card-actions">
          <a href="/libros/${esc(b.slug)}" class="btn btn-ghost">Detalles</a>
          <button class="btn-reading" data-reading="${esc(b.slug)}" aria-pressed="false">＋ Añadir a mi lista</button>
        </div>
      </div></article>`;
  }
  function renderPage(append) {
    const slice = allResults.slice(append ? rendered : 0, rendered + PAGE);
    const html = slice.map(MODE === 'facciones' ? factionCard : bookCard).join('');
    if (append) grid.insertAdjacentHTML('beforeend', html);
    else grid.innerHTML = html || '<p class="empty-state">No hay resultados con esos filtros. Prueba a quitar alguno.</p>';
    rendered = append ? rendered + slice.length : slice.length;
    grid.querySelectorAll('.card-flip, .book-card').forEach(el => {
      if (reduced) return;
      el.classList.add('card-enter');
      requestAnimationFrame(() => el.classList.add('card-enter-active'));
    });
    if (loadMore) {
      const left = allResults.length - rendered;
      loadMore.hidden = left <= 0;
      loadMore.textContent = `Mostrar más (quedan ${left})`;
    }
    if (window.NeofitoSyncButtons) window.NeofitoSyncButtons();
  }
  function updateCount(n) {
    if (!countEl) return;
    const w = MODE === 'facciones' ? (n === 1 ? 'facción' : 'facciones') : (n === 1 ? 'libro' : 'libros');
    countEl.textContent = `${n} ${w} ${n === 1 ? 'encontrado' : 'encontrados'}`;
  }

  // ---------- Fetch ----------
  let reqId = 0;
  async function refresh() {
    syncUrl();
    renderChips();
    const id = ++reqId;
    skeleton(6);
    try {
      const r = await fetch(ENDPOINT + '?' + stateToParams().toString(), { headers: { Accept: 'application/json' } });
      if (!r.ok) throw new Error('HTTP ' + r.status);
      const data = await r.json();
      if (id !== reqId) return;
      lastFacets = data.facets || {};
      allResults = sortResults(data.results || []);
      rendered = 0;
      renderFacets();
      renderPage(false);
      updateCount(data.total ?? allResults.length);
    } catch (e) {
      if (id !== reqId) return;
      grid.innerHTML = '<p class="empty-state">Error al cargar los resultados. Inténtalo de nuevo.</p>';
      if (countEl) countEl.textContent = 'Error de carga';
    }
  }

  // ---------- Eventos ----------
  let deb = null;
  if (qInput) qInput.addEventListener('input', () => { clearTimeout(deb); deb = setTimeout(() => { state.q = qInput.value.trim(); refresh(); }, 250); });
  if (sortSel) sortSel.addEventListener('change', () => { state.sort = sortSel.value; allResults = sortResults(allResults); rendered = 0; renderPage(false); syncUrl(); });
  if (clearBtn) clearBtn.addEventListener('click', () => {
    state.q = ''; if (qInput) qInput.value = '';
    CONFIG.facets.forEach(f => state.facets[f.key] = f.type === 'multi' ? [] : null);
    refresh();
  });
  if (loadMore) loadMore.addEventListener('click', () => renderPage(true));
  if (toggleBtn && sidebar) toggleBtn.addEventListener('click', () => {
    const open = sidebar.classList.toggle('is-open');
    toggleBtn.setAttribute('aria-expanded', String(open));
  });
  const vg = document.getElementById('viewGrid'), vl = document.getElementById('viewList');
  function setView(v) {
    state.view = v;
    grid.classList.toggle('list-view', v === 'list');
    if (vg) { vg.classList.toggle('is-active', v === 'grid'); vg.setAttribute('aria-pressed', String(v === 'grid')); }
    if (vl) { vl.classList.toggle('is-active', v === 'list'); vl.setAttribute('aria-pressed', String(v === 'list')); }
  }
  if (vg) vg.addEventListener('click', () => setView('grid'));
  if (vl) vl.addEventListener('click', () => setView('list'));

  // ---------- Arranque ----------
  paramsToState(new URLSearchParams(location.search));
  refresh();
})();