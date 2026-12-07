/**
 * starter.js — Asistente ramificado "Cómo empezar".
 * Lee el árbol de data/starter-guide.json (embebid en #sgData), recorre nodos con
 * ramificaciones (ROUTE:tabla y set), genera un plan personalizado, lo guarda en
 * localStorage y permite exportarlo a PDF temático (plan-pdf.js + jsPDF local), texto o impresión.
 */
(function () {
  'use strict';

  let DATA = {};
  try { DATA = JSON.parse((document.getElementById('sgData') || {}).textContent || '{}'); } catch (e) { DATA = {}; }
  if (!DATA.nodos) return;

  // Nombres de las facciones (slug -> nombre) para mostrar "Ultramarines" y no "/facciones/ultramarines".
  let NOMBRES = {};
  try { NOMBRES = JSON.parse((document.getElementById('sgNombres') || {}).textContent || '{}'); } catch (e) { NOMBRES = {}; }

  const LS_KEY = 'neofito_starter_plan';
  const wizard = document.getElementById('sgWizard');
  const qBox = document.getElementById('sgQuestion');
  const prevBtn = document.getElementById('sgPrev');
  const fill = document.getElementById('sgProgressFill');
  const ptext = document.getElementById('sgProgressText');
  const hint = document.getElementById('sgHint');
  const resultBox = document.getElementById('sgResult');
  const savedBox = document.getElementById('sgSaved');

  const perfil = {};
  let historial = [];
  let nodoActual = 'exp';
  const MAX_PASOS = 9;

  // ---------- utilidades ----------
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  // Precio orientativo con una sola tilde, venga o no en el dato ("~90 €" o "8 €").
  const aprox = v => (String(v).startsWith('~') ? String(v) : '~' + v);
  const nombreFaccion = slug => NOMBRES[slug] || slug;
  function uniEfectivo() { return perfil.universo === 'cualquiera' || !perfil.universo ? '40k' : perfil.universo; }

  function siguienteDe(opcion) {
    let next = opcion.next;
    if (typeof next === 'string' && next.startsWith('ROUTE:')) {
      const tabla = next.slice(6);
      next = (DATA.rutas[tabla] || {})[perfil.interes] || 'RESULT';
    }
    return next;
  }

  // ---------- render de nodo ----------
  function renderNodo(id) {
    nodoActual = id;
    const nodo = DATA.nodos[id];
    const paso = historial.length + 1;
    if (fill) fill.style.width = Math.min(100, Math.round((paso - 1) / MAX_PASOS * 100)) + '%';
    if (ptext) ptext.textContent = `Paso ${paso}`;
    if (hint) hint.textContent = 'Elige una opción para continuar';
    prevBtn.disabled = historial.length === 0;

    qBox.innerHTML = `
      <fieldset class="quiz-question">
        <legend>${esc(nodo.texto)}</legend>
        <div class="quiz-options">
          ${nodo.opciones.map(o => `
            <label class="quiz-option ${perfil[id] === o.valor ? 'is-selected' : ''}">
              <input type="radio" name="${id}" value="${esc(o.valor)}" ${perfil[id] === o.valor ? 'checked' : ''}>
              <span>${esc(o.texto)}</span>
            </label>`).join('')}
        </div>
      </fieldset>`;

    qBox.querySelectorAll('input[type="radio"]').forEach(inp => {
      inp.addEventListener('change', () => {
        const opcion = nodo.opciones.find(o => o.valor === inp.value);
        elegir(opcion);
      });
    });
  }

  function elegir(opcion) {
    perfil[nodoActual] = opcion.valor;
    if (opcion.set) Object.assign(perfil, opcion.set);
    historial.push({ nodo: nodoActual });
    const next = siguienteDe(opcion);
    if (next === 'RESULT') mostrarResultado();
    else renderNodo(next);
  }

  prevBtn.addEventListener('click', () => {
    if (!historial.length) return;
    const last = historial.pop();
    renderNodo(last.nodo);
  });

  // ---------- cálculo del plan ----------
  function elegirFormato() {
    for (const regla of (DATA.reglas_formato || [])) {
      const ok = Object.entries(regla.cond || {}).every(([campo, vals]) => vals.includes(perfil[campo]));
      if (ok) return regla.formato;
    }
    return 'combatpatrol';
  }

  function construirResultado() {
    const formatoId = elegirFormato();
    const formato = DATA.formatos[formatoId] || DATA.formatos.combatpatrol;
    const uni = uniEfectivo();
    const media = DATA.media_por_universo[perfil.universo] || DATA.media_por_universo[uni] || DATA.media_por_universo.cualquiera;
    const faccionSlug = ((DATA.faccion_sugerida[uni] || {})[perfil.interes]) || ((DATA.faccion_sugerida[uni] || {}).jugar) || 'space-marines';
    const nota = DATA.notas_interes[perfil.interes] || '';

    const plan = (DATA.plan30 || []).map(sem => ({
      semana: sem.semana, titulo: sem.titulo,
      hitos: sem.hitos.map(h => h
        .replace('{producto}', formato.producto)
        .replace('{libro}', media.libro)
        .replace('{vj}', media.vj))
    }));

    return { formatoId, formato, uni, media, faccionSlug, nota, plan, perfil: { ...perfil }, fecha: new Date().toISOString() };
  }

  // ---------- render del resultado ----------
  function mostrarResultado() {
    const r = construirResultado();
    wizard.hidden = true;
    savedBox.hidden = true;
    resultBox.hidden = false;

    resultBox.innerHTML = `
      <h2 class="section-title">Tu plan personalizado</h2>

      <article class="sg-block">
        <h3>a) Tu primer paso esta semana</h3>
        <p>${esc(r.nota || 'Empieza sin prisa: lo importante es dar el primer paso esta misma semana.')}</p>
        <p><strong>Formato recomendado:</strong> ${esc(r.formato.nombre)} — ${esc(r.formato.descripcion)}</p>
      </article>

      <article class="sg-block">
        <h3>b) Tu primera compra</h3>
        <p><strong>Producto:</strong> ${esc(r.formato.producto)} (<strong>${esc(r.formato.coste)}</strong>).</p>
        <p class="sg-alt">Alternativa más barata: ${esc(r.formato.alt)} (${esc(aprox(r.formato.coste_alt))}).</p>
        <p><strong>Miniaturas:</strong> ${esc(r.formato.minis)} · <strong>Espacio:</strong> ${esc(r.formato.espacio)} · <strong>Tiempo:</strong> ${esc(r.formato.tiempo)}</p>
        <a class="btn btn-primary" href="${esc(r.formato.url)}">${esc(r.formato.etiqueta)}</a>
      </article>

      <article class="sg-block">
        <h3>c) Primer libro, videojuego y contenido audiovisual</h3>
        <ul>
          <li>📖 <a href="/libros/${esc(r.media.libro_slug)}">${esc(r.media.libro)}</a></li>
          <li>🎮 ${esc(r.media.vj)}</li>
          <li>📺 ${esc(r.media.av)}</li>
        </ul>
      </article>

      <article class="sg-block">
        <h3>d) Tu ruta de 30 días</h3>
        <ol class="sg-plan">
          ${r.plan.map(s => `<li><strong>${esc(s.titulo)}</strong><ul>${s.hitos.map(h => `<li>${esc(h)}</li>`).join('')}</ul></li>`).join('')}
        </ol>
      </article>

      <article class="sg-block">
        <h3>e) Tu facción y formato</h3>
        <p>Te encaja <a href="/facciones/${esc(r.faccionSlug)}">${esc(nombreFaccion(r.faccionSlug))}</a> en el formato <strong>${esc(r.formato.nombre)}</strong>.
        ${r.formatoId === 'killteam' ? 'Consulta la <a href="/kill-team/">guía de Kill Team</a>.'
          : r.uni === 'aos' ? 'Cuando domines la caja, amplía tu ejército con una segunda caja de tu facción.'
          : 'Cuando domines la caja, da el salto a <a href="/kill-team/">Kill Team</a> o amplía tu ejército.'}</p>
        <p><a class="btn btn-ghost" href="/quiz/">Afinar con el quiz de facción</a></p>
      </article>

      <div class="card-actions sg-actions">
        <button type="button" class="btn btn-primary" id="sgPdf">⬇ Descargar PDF</button>
        <button type="button" class="btn btn-ghost" id="sgTxt">⬇ Descargar .txt</button>
        <button type="button" class="btn btn-ghost" id="sgPrint">🖨 Imprimir</button>
        <button type="button" class="btn btn-ghost" id="sgRestart">↺ Rehacer test</button>
      </div>`;

    guardar(r);
    enlazarAcciones(r);
  }

  // ---------- texto plano del plan (para txt/PDF) ----------
  function planTexto(r) {
    const L = [];
    L.push('GUÍA DEL NEÓFITO — PLAN PARA EMPEZAR');
    L.push('Generado: ' + new Date(r.fecha).toLocaleString('es-ES'));
    L.push('');
    L.push('FORMATO: ' + r.formato.nombre + ' (' + r.formato.coste + ')');
    L.push('  ' + r.formato.descripcion);
    L.push('  Primera compra: ' + r.formato.producto);
    L.push('  Alternativa barata: ' + r.formato.alt + ' (' + aprox(r.formato.coste_alt) + ')');
    L.push('');
    L.push('RECOMENDACIONES:');
    L.push('  Libro: ' + r.media.libro);
    L.push('  Videojuego: ' + r.media.vj);
    L.push('  Audiovisual: ' + r.media.av);
    L.push('');
    L.push('RUTA DE 30 DÍAS:');
    r.plan.forEach(s => { L.push('  ' + s.titulo); s.hitos.forEach(h => L.push('    - ' + h)); });
    L.push('');
    L.push('FACCIÓN SUGERIDA: ' + nombreFaccion(r.faccionSlug) + ' (/facciones/' + r.faccionSlug + ')');
    L.push('FORMATO: ' + r.formato.nombre + ' -> ' + r.formato.url);
    if (r.nota) { L.push(''); L.push('NOTA: ' + r.nota); }
    return L.join('\n');
  }

  function enlazarAcciones(r) {
    const txt = planTexto(r);
    document.getElementById('sgTxt').addEventListener('click', () => {
      const blob = new Blob([txt], { type: 'text/plain;charset=utf-8' });
      const a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = 'plan-warhammer.txt';
      a.click();
      URL.revokeObjectURL(a.href);
    });
    document.getElementById('sgPrint').addEventListener('click', () => window.print());
    document.getElementById('sgPdf').addEventListener('click', async (ev) => {
      const boton = ev.currentTarget;
      if (!window.PlanPDF) {
        alert('No se pudo cargar el generador de PDF. Usa "Descargar .txt" o "Imprimir".');
        return;
      }
      const texto = boton.textContent;
      boton.disabled = true;
      boton.textContent = 'Sellando el pergamino…';
      try {
        await window.PlanPDF.descargar(r, {
          nombres: NOMBRES, rutaFuentes: resultBox.dataset.fuentesPdf, rutaJsPDF: resultBox.dataset.jspdf,
        });
      } catch (e) {
        alert('No se pudo generar el PDF. Usa "Descargar .txt" o "Imprimir".');
      } finally {
        boton.disabled = false;
        boton.textContent = texto;
      }
    });
    document.getElementById('sgRestart').addEventListener('click', reiniciar);
  }

  // ---------- localStorage ----------
  function guardar(r) { try { localStorage.setItem(LS_KEY, JSON.stringify(r)); } catch (e) {} }
  function leerGuardado() { try { return JSON.parse(localStorage.getItem(LS_KEY) || 'null'); } catch (e) { return null; } }

  function reiniciar() {
    Object.keys(perfil).forEach(k => delete perfil[k]);
    historial = [];
    resultBox.hidden = true;
    resultBox.innerHTML = '';
    wizard.hidden = false;
    savedBox.hidden = true;
    renderNodo('exp');
  }

  // ---------- arranque ----------
  const guardado = leerGuardado();
  if (guardado && guardado.formato) {
    savedBox.hidden = false;
    document.getElementById('sgViewSaved').addEventListener('click', () => {
      savedBox.hidden = true;
      wizard.hidden = true;
      resultBox.hidden = false;
      // Reconstruye el resultado desde el objeto guardado.
      const r = guardado;
      Object.assign(perfil, r.perfil || {});
      mostrarResultadoDesde(r);
    });
    document.getElementById('sgRedo').addEventListener('click', () => { localStorage.removeItem(LS_KEY); reiniciar(); });
    renderNodo('exp');
  } else {
    renderNodo('exp');
  }

  // Renderiza un resultado ya guardado sin recalcular.
  function mostrarResultadoDesde(r) {
    resultBox.innerHTML = `
      <h2 class="section-title">Tu plan guardado</h2>
      <pre class="sg-pre">${esc(planTexto(r))}</pre>
      <div class="card-actions sg-actions">
        <button type="button" class="btn btn-primary" id="sgPdf">⬇ Descargar PDF</button>
        <button type="button" class="btn btn-ghost" id="sgTxt">⬇ Descargar .txt</button>
        <button type="button" class="btn btn-ghost" id="sgPrint">🖨 Imprimir</button>
        <button type="button" class="btn btn-ghost" id="sgRestart">↺ Rehacer test</button>
      </div>`;
    enlazarAcciones(r);
  }
})();