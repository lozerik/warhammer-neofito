/**
 * quiz.js — Dos modos:
 *  A) En /quiz/ : navegación pregunta a pregunta con barra de progreso y botón Atrás.
 *  B) En el resultado: botón "Compartir" (Web Share API + fallback portapapeles).
 */
(function () {
  'use strict';

  // ---------- Modo B: compartir resultado ----------
  const shareBtn = document.getElementById('shareResult');
  if (shareBtn) {
    const primary = document.querySelector('.result-card:not(.result-card--alt)');
    const name = primary ? (primary.querySelector('.result-name') || {}).textContent || '' : '';
    const motto = primary ? (primary.querySelector('.result-motto') || {}).textContent || '' : '';
    const pct = primary ? (primary.querySelector('.badge--level') || {}).textContent || '' : '';
    const shareText = `Mi facción de Warhammer es ${name} (${pct}) — "${motto}". Descubre la tuya en la Guía del Neófito.`;
    shareBtn.addEventListener('click', async () => {
      if (navigator.share) { try { await navigator.share({ title: 'Mi facción de Warhammer', text: shareText, url: location.href }); return; } catch (e) {} }
      try {
        await navigator.clipboard.writeText(shareText + '\n' + location.href);
        const o = shareBtn.textContent; shareBtn.textContent = '✓ Copiado'; shareBtn.disabled = true;
        setTimeout(() => { shareBtn.textContent = o; shareBtn.disabled = false; }, 2200);
      } catch (e) {}
    });
    return;
  }

  // ---------- Modo A: navegación pregunta a pregunta ----------
  const form = document.getElementById('quizForm');
  if (!form) return;
  const steps = Array.from(form.querySelectorAll('.quiz-question'));
  const prevBtn = document.getElementById('quizPrev');
  const nextBtn = document.getElementById('quizNext');
  const submitBtn = document.getElementById('quizSubmit');
  const fill = document.getElementById('quizProgressFill');
  const ptext = document.getElementById('quizProgressText');
  let current = 0;

  function answered(i) {
    return !!form.querySelector(`input[name="${steps[i].querySelector('input').name}"]:checked`);
  }
  function show(i) {
    current = Math.max(0, Math.min(steps.length - 1, i));
    steps.forEach((s, k) => { s.hidden = k !== current; });
    prevBtn.disabled = current === 0;
    const last = current === steps.length - 1;
    nextBtn.hidden = last;
    submitBtn.hidden = !last;
    const pct = Math.round(((current) / steps.length) * 100);
    if (fill) fill.style.width = pct + '%';
    if (ptext) ptext.textContent = `Pregunta ${current + 1} de ${steps.length}`;
    const first = steps[current].querySelector('input');
    if (first) first.focus({ preventScroll: false });
  }

  nextBtn.addEventListener('click', () => {
    if (!answered(current)) {
      const legend = steps[current].querySelector('legend');
      alert('Elige una opción antes de continuar.');
      if (legend) legend.focus ? legend.focus() : null;
      return;
    }
    show(current + 1);
  });
  prevBtn.addEventListener('click', () => show(current - 1));

  form.addEventListener('submit', e => {
    for (let i = 0; i < steps.length; i++) {
      if (!answered(i)) { e.preventDefault(); show(i); alert('Responde todas las preguntas antes de ver tu resultado.'); return; }
    }
  });

  show(0);
})();