/**
 * killteam.js — Pestañas, filtros, ordenación, selección múltiple + comparador modal,
 * y selector de primer comando.
 */
(function () {
  'use strict';

  // ===== Pestañas =====
  document.querySelectorAll('.tabs .tab-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const tab = btn.dataset.tab;
      document.querySelectorAll('.tabs .tab-btn').forEach(b => {
        b.classList.toggle('is-active', b === btn);
        b.setAttribute('aria-selected', String(b === btn));
      });
      document.querySelectorAll('.tab-panel').forEach(p => {
        const isActive = p.id === 'tab-' + tab;
        p.classList.toggle('is-active', isActive);
        p.hidden = !isActive;
      });
    });
  });

  // ===== Datos iniciales (leer de las tarjetas ya renderizadas) =====
  const grid = document.getElementById('ktGrid');
  const cards = Array.from(grid.querySelectorAll('.kt-card'));
  const fE = document.getElementById('ktEstilo');
  const fD = document.getElementById('ktDificultad');
  const fS = document.getElementById('ktSort');
  const selCount = document.getElementById('ktSelectionCount');
  const viewGrid = document.getElementById('ktViewGrid');
  const viewList = document.getElementById('ktViewList');

  function getData(card) {
    return {
      el: card,
      slug: card.dataset.slug,
      estilo: card.dataset.estilo,
      dificultad: card.dataset.dificultad,
      precio: parseFloat(card.dataset.precio),
      nombre: card.querySelector('.kt-card-title').textContent.trim(),
    };
  }

  const diffOrder = { principiante: 0, medio: 1, avanzado: 2 };

  function applyFiltersAndSort() {
    const e = fE ? fE.value : '';
    const d = fD ? fD.value : '';
    const s = fS ? fS.value : 'nombre';
    let visibles = 0;

    // Filtrar
    cards.forEach(card => {
      const matchE = !e || card.dataset.estilo.includes(e);
      const matchD = !d || card.dataset.dificultad === d;
      const show = matchE && matchD;
      card.hidden = !show;
      if (show) visibles++;
    });

    // Ordenar
    const arr = cards.filter(c => !c.hidden).map(getData);
    let sorted = [...arr];
    if (s === 'nombre') sorted.sort((a, b) => a.nombre.localeCompare(b.nombre, 'es'));
    else if (s === 'precio-asc') sorted.sort((a, b) => a.precio - b.precio);
    else if (s === 'precio-desc') sorted.sort((a, b) => b.precio - a.precio);
    else if (s === 'dificultad') sorted.sort((a, b) => (diffOrder[a.dificultad] ?? 9) - (diffOrder[b.dificultad] ?? 9));

    // Reordenar en el DOM
    sorted.forEach(item => grid.appendChild(item.el));

    if (selCount) selCount.textContent = visibles === cards.length
      ? `Mostrando los ${visibles} comandos oficiales`
      : `${visibles} comandos coinciden con los filtros`;
  }

  if (fE) fE.addEventListener('change', applyFiltersAndSort);
  if (fD) fD.addEventListener('change', applyFiltersAndSort);
  if (fS) fS.addEventListener('change', applyFiltersAndSort);
  applyFiltersAndSort();

  // ===== Vista grid/lista =====
  function setView(v) {
    grid.classList.toggle('list-view', v === 'list');
    viewGrid.classList.toggle('is-active', v === 'grid');
    viewGrid.setAttribute('aria-pressed', String(v === 'grid'));
    viewList.classList.toggle('is-active', v === 'list');
    viewList.setAttribute('aria-pressed', String(v === 'list'));
  }
  viewGrid.addEventListener('click', () => setView('grid'));
  viewList.addEventListener('click', () => setView('list'));

  // ===== Comparador =====
  const modal = document.getElementById('ktCompareModal');
  const modalBody = document.getElementById('ktCompareBody');
  const modalClose = document.getElementById('ktCompareClose');
  const compareToggle = document.getElementById('ktCompareToggle');

  function getSelected() {
    return Array.from(grid.querySelectorAll('input[data-cmd-slug]:checked'))
      .map(i => cards.find(c => c.dataset.slug === i.dataset.cmdSlug));
  }

  function openCompare() {
    const sel = getSelected();
    if (!sel.length) { alert('Selecciona al menos un comando para comparar.'); return; }
    if (sel.length > 4) { alert('Puedes comparar hasta 4 comandos a la vez.'); return; }

    const fields = [
      { l: 'Facción', fn: c => c.querySelector('.kt-card-faction').textContent },
      { l: 'Estilo', fn: c => c.querySelector('.kt-card-style').textContent },
      { l: 'Dificultad', fn: c => c.dataset.dificultad.charAt(0).toUpperCase() + c.dataset.dificultad.slice(1) },
      { l: 'Precio', fn: c => c.querySelector('.kt-card-price').textContent },
      { l: 'Agentes', fn: c => c.querySelector('.kt-card-minis').textContent },
      { l: 'Fortalezas', fn: c => Array.from(c.querySelectorAll('.kt-card-strengths li')).map(li => li.textContent.replace('✓ ','')).join(', ') },
      { l: 'Debilidades', fn: c => Array.from(c.querySelectorAll('.kt-card-weaknesses li')).map(li => li.textContent.replace('✗ ','')).join(', ') },
    ];
    const rows = fields.map(f =>
      `<tr><th scope="row">${f.l}</th>${sel.map(c => `<td>${f.fn(c)}</td>`).join('')}</tr>`
    ).join('');
    modalBody.innerHTML = `
      <table class="kt-compare-table">
        <thead><tr><th></th>${sel.map(c => `<th>${c.querySelector('.kt-card-title').textContent}</th>`).join('')}</tr></thead>
        <tbody>${rows}</tbody>
      </table>`;
    modal.hidden = false;
    document.body.style.overflow = 'hidden';
  }

  function closeCompare() {
    modal.hidden = true;
    document.body.style.overflow = '';
  }

  compareToggle.addEventListener('click', openCompare);
  modalClose.addEventListener('click', closeCompare);
  modal.addEventListener('click', e => { if (e.target === modal) closeCompare(); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && !modal.hidden) closeCompare(); });

  // ===== Selector de primer comando =====
  const selector = document.getElementById('ktSelector');
  if (!selector) return;
  const questionBox = document.getElementById('ktQuestion');
  const prevBtn = document.getElementById('ktPrev');
  const nextBtn = document.getElementById('ktNext');
  const progressFill = document.getElementById('ktProgressFill');
  const progressText = document.getElementById('ktProgressText');
  const resultBox = document.getElementById('ktResult');

  fetch('/kill-team/api/selector').then(r => r.json()).then(data => {
    const preguntas = data.preguntas;
    const comandos = data.equipos.map(eq => ({
      ...eq,
      estilo: eq.estilo.toLowerCase(),
      fortalezas: eq.fortalezas || [],
      debilidades: eq.debilidades || [],
      nombre_es: eq.nombre,
    }));
    const respuestas = {};
    let current = 0;

    function showQuestion(i) {
      current = i;
      const q = preguntas[i];
      const sel = respuestas[q.id];
      questionBox.innerHTML = `
        <fieldset class="quiz-question">
          <legend>${i + 1}. ${q.texto}</legend>
          <div class="quiz-options">
            ${q.respuestas.map(r => `
              <label class="quiz-option ${sel === r.valor ? 'is-selected' : ''}">
                <input type="radio" name="${q.id}" value="${r.valor}" ${sel === r.valor ? 'checked' : ''}>
                <span>${r.texto}</span>
              </label>
            `).join('')}
          </div>
        </fieldset>`;
      questionBox.querySelectorAll('input[type="radio"]').forEach(inp => {
        inp.addEventListener('change', () => {
          respuestas[q.id] = inp.value;
          questionBox.querySelectorAll('.quiz-option').forEach(o => o.classList.remove('is-selected'));
          inp.closest('.quiz-option').classList.add('is-selected');
        });
      });
      prevBtn.disabled = i === 0;
      nextBtn.hidden = i === preguntas.length - 1;
      nextBtn.textContent = i === preguntas.length - 2 ? 'Ver recomendación →' : 'Siguiente →';
      if (progressFill) progressFill.style.width = Math.round(((i + 1) / preguntas.length) * 100) + '%';
      if (progressText) progressText.textContent = `Pregunta ${i + 1} de ${preguntas.length}`;
    }

    function showResult() {
      const est = respuestas.estilo;
      const exp = respuestas.experiencia;
      const pre = respuestas.presupuesto;
      const estetica = respuestas.estetica;

      const scored = comandos.map(cmd => {
        let score = 0;

        // Estilo de juego (peso alto)
        if (est) {
          const keywords = {
            disparo: ['disparo', 'táctico', 'distancia', 'precisión'],
            melee: ['melé', 'cuerpo', 'brutal', 'salvaje', 'hacha', 'espada'],
            sigilo: ['sigilo', 'emboscada', 'infiltra', 'trampa'],
            elite: ['élite', 'elite', 'veterano', 'especialista'],
            horda: ['horda', 'muchas', 'satura', 'enjambre'],
          };
          const haystack = (cmd.estilo + ' ' + cmd.descripcion + ' ' + cmd.fortalezas.join(' ')).toLowerCase();
          (keywords[est] || []).forEach(k => { if (haystack.includes(k)) score += 5; });
        }

        // Experiencia (coincide con dificultad)
        if (exp === 'novato' && cmd.dificultad === 'principiante') score += 3;
        else if (exp === 'veterano' && cmd.dificultad === 'avanzado') score += 2;
        else if (exp === 'medio' && cmd.dificultad === 'medio') score += 3;

        // Presupuesto
        if (pre === 'bajo' && cmd.precio <= 60) score += 2;
        if (pre === 'alto') score += 1;

        // Estética
        const esteticaMap = {
          religioso: ['sororitas', 'sisters', 'inquisition', 'mántifex', 'santificador'],
          tecnologico: ['mechanicus', 't\'au', 'exarmadura', 'skitarii'],
          oscuro: ['necron', 'genestealer', 'harlequin'],
          guerrero: ['space', 'wolf', 'deathwatch', 'lobo'],
        };
        if (estetica && estetica !== 'cualquiera') {
          const hay = (cmd.faccion + ' ' + cmd.nombre + ' ' + cmd.slug).toLowerCase();
          (esteticaMap[estetica] || []).forEach(k => { if (hay.includes(k)) score += 2; });
        }

        return { cmd, score };
      }).sort((a, b) => b.score - a.score);

      const top = scored[0].cmd;
      const alts = scored.slice(1, 3);

      resultBox.innerHTML = `
        <article class="result-card" style="--accent: ${top.color || 'var(--accent)'}">
          <h2 class="result-name">${top.nombre}</h2>
          <p class="result-motto">${top.faccion} — ${top.estilo}</p>
          <p class="result-desc">${top.descripcion}</p>
          <div class="result-grid">
            <div><strong>Fortalezas:</strong><ul>${top.fortalezas.map(f => `<li>✓ ${f}</li>`).join('')}</ul></div>
            <div><strong>Debilidades:</strong><ul>${top.debilidades.map(d => `<li>✗ ${d}</li>`).join('')}</ul></div>
          </div>
          <p><strong>Para ti porque:</strong> ${top.para_quien}</p>
          <p><strong>Producto:</strong> ${top.productos}</p>
          <p><strong>Coste:</strong> ${top.precio.toFixed(2).replace('.', ',')} €</p>
        </article>
        ${alts.length ? `
          <h3 style="margin-top:2rem">Alternativas muy recomendadas</h3>
          <div class="grid grid-2">
            ${alts.map(a => `<article class="panel">
              <h4>${a.cmd.nombre}</h4>
              <p><em>${a.cmd.faccion}</em></p>
              <p>${a.cmd.descripcion}</p>
              <p>${a.cmd.precio.toFixed(2).replace('.', ',')} €</p>
            </article>`).join('')}
          </div>` : ''}
        <div class="card-actions" style="margin-top:2rem">
          <button type="button" class="btn btn-ghost" id="ktRestart">Repetir test</button>
        </div>`;
      resultBox.hidden = false;
      questionBox.hidden = true;
      prevBtn.hidden = true;
      nextBtn.hidden = true;
      document.getElementById('ktRestart').addEventListener('click', () => {
        Object.keys(respuestas).forEach(k => delete respuestas[k]);
        questionBox.hidden = false;
        prevBtn.hidden = false;
        resultBox.hidden = true;
        showQuestion(0);
      });
    }

    prevBtn.addEventListener('click', () => showQuestion(Math.max(0, current - 1)));
    nextBtn.addEventListener('click', () => {
      const q = preguntas[current];
      if (!respuestas[q.id]) { alert('Elige una opción antes de continuar.'); return; }
      if (current === preguntas.length - 1) showResult();
      else showQuestion(current + 1);
    });

    showQuestion(0);
  }).catch(err => {
    questionBox.innerHTML = '<p class="empty-state">No se pudo cargar el selector. Inténtalo más tarde.</p>';
    console.error('killteam selector:', err);
  });
})();