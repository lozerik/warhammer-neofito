/**
 * video.js — Reproductor de YouTube con IFrame API, lista de candidatos en cascada
 * y respaldo cinemático procedural si ningún candidato permite incrustación.
 * data-yt="id1,id2,id3" prueba en orden y usa el primero que funcione.
 */
(function () {
  'use strict';

  let apiPromise = null;
  function loadAPI() {
    if (apiPromise) return apiPromise;
    apiPromise = new Promise(resolve => {
      if (window.YT && window.YT.Player) return resolve(window.YT);
      const prev = window.onYouTubeIframeAPIReady;
      window.onYouTubeIframeAPIReady = function () { if (prev) prev(); resolve(window.YT); };
      const s = document.createElement('script');
      s.src = 'https://www.youtube.com/iframe_api';
      s.async = true;
      document.head.appendChild(s);
    });
    return apiPromise;
  }

  function finalFallback(shell, ids, titulo) {
    const player = shell.querySelector('.video-player');
    if (player) player.remove();
    let fb = shell.querySelector('.video-fallback');
    if (!fb) { fb = document.createElement('div'); fb.className = 'video-fallback'; shell.insertBefore(fb, shell.querySelector('.video-openlink')); }
    fb.hidden = false;
    fb.innerHTML =
      '<p><strong>Ninguno de los vídeos seleccionados permite incrustación externa</strong> (habitual en cinemáticas oficiales con música licenciada). Mostramos una cinemática generada en tu navegador como respaldo.</p>' +
      '<p style="color:var(--fg-2);font-size:.9rem">Enlaces directos:</p>' +
      '<div class="card-actions">' +
      ids.map(id => '<a class="btn btn-ghost" href="https://www.youtube.com/watch?v=' + id + '" target="_blank" rel="noopener noreferrer">▶ Ver en YouTube</a>').join('') +
      '</div>';

    // Respaldo cinemático procedural
    const wrap = document.createElement('div');
    wrap.className = 'cine-wrap';
    wrap.style.marginTop = '.75rem';
    wrap.innerHTML = '<canvas class="cine-canvas" data-cine-title="' + (titulo || 'WARHAMMER').toUpperCase() + '"></canvas>';
    fb.after(wrap);
    const cv = wrap.querySelector('canvas');
    if (window.NeofitoCine && window.NeofitoCine.mount) window.NeofitoCine.mount(cv);
  }

  function mount(shell) {
    const ids = (shell.dataset.yt || '').split(',').map(s => s.trim()).filter(Boolean);
    const titulo = shell.dataset.titulo || 'Vídeo';
    const facade = shell.querySelector('.video-facade');
    if (!facade || !ids.length) return;
    const holder = document.createElement('div');
    holder.className = 'video-player';
    facade.replaceWith(holder);

    let idx = 0;
    let player = null;

    function tryNext() {
      if (idx >= ids.length) { finalFallback(shell, ids, titulo); return; }
      const id = ids[idx++];
      loadAPI().then(YT => {
        if (player && player.destroy) { try { player.destroy(); } catch (e) {} }
        holder.innerHTML = '';
        player = new YT.Player(holder, {
          videoId: id,
          playerVars: { autoplay: 1, rel: 0, playsinline: 1 },
          events: { onError: () => tryNext() }
        });
      }).catch(() => tryNext());
    }
    tryNext();
  }

  document.querySelectorAll('.video-shell .video-facade').forEach(f => {
    f.addEventListener('click', () => mount(f.closest('.video-shell')));
  });
})();