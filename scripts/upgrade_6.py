"""Upgrade 6: macros de Jinja + JS completo (filtros, comparador, timeline, quiz, adventure, partículas, glossary, tilt)."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
TPL = BASE / "app" / "templates"
JS = BASE / "static" / "js"

for d in ["macros"]:
    (TPL / d).mkdir(parents=True, exist_ok=True)

# ============ macros/seo.html ============
(TPL/"macros"/"seo.html").write_text("""{# Genera meta tags SEO + Open Graph. Uso: {{ seo.meta('Título', 'Desc', request.path) }} #}
{% macro meta(title, description, path) %}
  <meta name="description" content="{{ description }}">
  <meta property="og:title" content="{{ title }}">
  <meta property="og:description" content="{{ description }}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{{ request.host_url }}{{ path.lstrip('/') }}">
  <meta property="og:locale" content="es_ES">
  <meta name="twitter:card" content="summary">
{% endmacro %}
""", encoding="utf-8")

# ============ macros/ui.html ============
(TPL/"macros"/"ui.html").write_text("""{# Componentes UI reutilizables. #}
{% macro difficulty(dificultad) %}
  {% set niveles = {'principiante':('Principiante','badge--easy'),'medio':('Intermedio','badge--medium'),'avanzado':('Avanzado','badge--hard')} %}
  {% set label, cls = niveles.get(dificultad, (dificultad, 'badge--medium')) %}
  <span class="badge {{ cls }}">{{ label }}</span>
{% endmacro %}

{% macro badge(texto, cls='') %}<span class="badge {{ cls }}">{{ texto }}</span>{% endmacro %}

{% macro universe_badge(universo) %}
  {% if universo == '40k' %}<span class="badge badge--40k">Warhammer 40K</span>
  {% elif universo == 'aos' %}<span class="badge badge--aos">Age of Sigmar</span>
  {% elif universo == 'heresy' %}<span class="badge badge--heresy">Herejía de Horus</span>
  {% elif universo == 'fantasy' %}<span class="badge badge--fantasy">Fantasy</span>
  {% endif %}
{% endmacro %}

{% macro fav_button(slug) %}
  <button class="btn-fav" data-fav="{{ slug }}" aria-pressed="false" aria-label="Marcar como favorita">
    <span class="fav-icon" aria-hidden="true">★</span>
  </button>
{% endmacro %}

{% macro compare_button(slug) %}
  <button class="btn-compare" data-compare="{{ slug }}" aria-pressed="false" aria-label="Añadir al comparador">⇄ Comparar</button>
{% endmacro %}

{% macro reading_button(slug) %}
  <button class="btn-reading" data-reading="{{ slug }}" aria-pressed="false">＋ Añadir a mi lista</button>
{% endmacro %}

{% macro faction_link(slug, nombre) %}
  <a href="{{ url_for('facciones.detail', slug=slug) }}" class="chip-link">{{ nombre }}</a>
{% endmacro %}
""", encoding="utf-8")

# ============ macros/cards.html ============
(TPL/"macros"/"cards.html").write_text("""{# Tarjetas reutilizables: facción (flip) y libro. #}
{% from 'macros/ui.html' import difficulty, universe_badge, fav_button, compare_button, reading_button %}

{% macro faction_card(fac) %}
  <article class="card-flip" data-faction="{{ fac.slug }}"
           style="--accent: {{ fac.color.accent if fac.color else '#c8a24a' }}">
    <div class="card-flip-inner">
      <div class="card-face card-front">
        <div class="card-banner" aria-hidden="true"></div>
        <h3 class="card-title">{{ fac.nombre }}</h3>
        <p class="card-motto">{{ fac.lema }}</p>
        <div class="card-meta">
          {{ universe_badge(fac.universo) }}
          {{ difficulty(fac.dificultad) }}
        </div>
        <p class="card-hint" aria-hidden="true">Pasa el cursor para ver más</p>
      </div>
      <div class="card-face card-back">
        <p class="card-lore">{{ fac.lore[:220] }}{% if fac.lore|length > 220 %}…{% endif %}</p>
        <div class="card-actions">
          <a href="{{ url_for('facciones.detail', slug=fac.slug) }}" class="btn btn-primary">Ver ficha</a>
          {{ fav_button(fac.slug) }}
          {{ compare_button(fac.slug) }}
        </div>
      </div>
    </div>
  </article>
{% endmacro %}

{% macro book_card(book) %}
  <article class="book-card" data-book="{{ book.slug }}">
    <div class="book-cover" aria-hidden="true">
      <span class="book-cover-initial">{{ book.titulo[0] }}</span>
    </div>
    <div class="book-body">
      <h3 class="book-title">{{ book.titulo }}</h3>
      <p class="book-author">{{ book.autor }}</p>
      <p class="book-saga">{{ book.saga }}</p>
      <div class="card-meta">{{ universe_badge(book.universo) }}</div>
      <div class="card-actions">
        <a href="{{ url_for('libros.detail', slug=book.slug) }}" class="btn btn-ghost">Detalles</a>
        {{ reading_button(book.slug) }}
      </div>
    </div>
  </article>
{% endmacro %}
""", encoding="utf-8")

# ============ static/js/filters.js ============
(JS/"filters.js").write_text("""(function(){
  'use strict';
  const form = document.getElementById('filterBar');
  const grid = document.getElementById('factionGrid');
  if (!form || !grid) return;
  const inputs = form.querySelectorAll('input, select');
  let debounceId = null;

  function getParams(){
    const fd = new FormData(form);
    const p = new URLSearchParams();
    for (const [k,v] of fd.entries()) if (v && v.trim()) p.set(k, v.trim());
    return p;
  }
  function esc(s){ return String(s||'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])); }
  function diffCls(d){ return d==='principiante'?'easy':d==='avanzado'?'hard':'medium'; }
  function diffLbl(d){ return d==='principiante'?'Principiante':d==='avanzado'?'Avanzado':'Intermedio'; }

  function render(facs){
    grid.innerHTML = '';
    if (!facs.length){
      grid.innerHTML = '<p class="empty-state">No hay facciones que coincidan con esos filtros.</p>';
      return;
    }
    facs.forEach(f=>{
      const accent = (f.color && f.color.accent) || '#c8a24a';
      const a = document.createElement('article');
      a.className='card-flip'; a.dataset.faction=f.slug; a.style.setProperty('--accent',accent);
      a.innerHTML = `<div class="card-flip-inner">
        <div class="card-face card-front">
          <div class="card-banner"></div>
          <h3 class="card-title">${esc(f.nombre)}</h3>
          <p class="card-motto">${esc(f.lema||'')}</p>
          <div class="card-meta">
            <span class="badge badge--${f.universo==='40k'?'40k':'aos'}">${f.universo==='40k'?'Warhammer 40K':'Age of Sigmar'}</span>
            <span class="badge badge--${diffCls(f.dificultad)}">${diffLbl(f.dificultad)}</span>
          </div>
          <p class="card-hint">Pasa el cursor para ver más</p>
        </div>
        <div class="card-face card-back">
          <p class="card-lore"></p>
          <div class="card-actions"><a href="/facciones/${f.slug}" class="btn btn-primary">Ver ficha</a></div>
        </div></div>`;
      grid.appendChild(a);
    });
  }

  async function refresh(){
    const p = getParams();
    const url = '/facciones/api' + (p.toString()?'?'+p.toString():'');
    try{
      const r = await fetch(url,{headers:{'Accept':'application/json'}});
      if (!r.ok) throw new Error('HTTP '+r.status);
      render(await r.json());
    }catch(e){ console.warn('Filtros: fallback cliente',e); }
  }

  inputs.forEach(i=>{
    i.addEventListener('input',()=>{ clearTimeout(debounceId); debounceId=setTimeout(refresh,220); });
    i.addEventListener('change',refresh);
  });
  form.addEventListener('submit',e=>{ e.preventDefault(); refresh(); });
})();
""", encoding="utf-8")

# ============ static/js/compare.js ============
(JS/"compare.js").write_text("""(function(){
  'use strict';
  const tray=document.getElementById('compareTray'), items=document.getElementById('compareItems');
  const runBtn=document.getElementById('compareRun'), clearBtn=document.getElementById('compareClear');
  if(!tray||!items) return;
  const S = window.NeofitoStorage;

  function refresh(){
    const list=S.getCompareList();
    tray.hidden=list.length===0;
    items.innerHTML='';
    list.forEach(s=>{
      const d=document.createElement('div'); d.className='compare-item';
      d.innerHTML=`<span>${s.replace(/-/g,' ')}</span><button type="button" data-remove="${s}">✕</button>`;
      items.appendChild(d);
    });
    items.querySelectorAll('[data-remove]').forEach(b=>b.addEventListener('click',()=>{
      S.removeCompare(b.dataset.remove);
      document.dispatchEvent(new CustomEvent('neofito:compare-changed',{detail:{list:S.getCompareList()}}));
    }));
  }
  document.addEventListener('neofito:compare-changed',refresh);
  if(clearBtn) clearBtn.addEventListener('click',()=>{ S.clearCompare(); refresh(); });
  if(runBtn) runBtn.addEventListener('click',async()=>{
    const slugs=S.getCompareList(); if(!slugs.length) return;
    try{
      const all = await (await fetch('/facciones/api')).json();
      const facs=slugs.map(s=>all.find(f=>f.slug===s)).filter(Boolean);
      openModal(facs);
    }catch(e){ alert('No se han podido cargar las facciones.'); }
  });

  function openModal(facs){
    const prev=document.getElementById('compareModal'); if(prev) prev.remove();
    const m=document.createElement('div'); m.id='compareModal'; m.className='modal-overlay';
    const rows=[
      {l:'Universo',fn:f=>f.universo==='40k'?'Warhammer 40K':'Age of Sigmar'},
      {l:'Grupo',fn:f=>f.grupo||'—'},{l:'Dificultad',fn:f=>f.dificultad||'—'},
      {l:'Estilo',fn:f=>f.estilo_juego||'—'},{l:'Tono',fn:f=>(f.tono||[]).join(', ')||'—'}
    ].map(r=>`<tr><th>${r.l}</th>${facs.map(f=>`<td>${r.fn(f)}</td>`).join('')}</tr>`).join('');
    m.innerHTML=`<div class="modal"><div class="modal-header"><h2>Comparador</h2>
      <button type="button" class="modal-close">✕</button></div>
      <div class="modal-body"><table class="compare-table">
        <thead><tr><th></th>${facs.map(f=>`<th>${f.nombre}</th>`).join('')}</tr></thead>
        <tbody>${rows}</tbody></table></div></div>`;
    document.body.appendChild(m);
    m.querySelector('.modal-close').addEventListener('click',()=>m.remove());
    m.addEventListener('click',e=>{ if(e.target===m) m.remove(); });
  }

  const st=document.createElement('style');
  st.textContent=`.modal-overlay{position:fixed;inset:0;background:rgba(0,0,0,.75);z-index:1000;display:flex;align-items:center;justify-content:center;padding:1rem}
.modal{background:#14141a;border:1px solid #2d2d38;border-radius:12px;max-width:900px;width:100%;max-height:90vh;overflow:auto}
.modal-header{display:flex;justify-content:space-between;padding:1rem 1.5rem;border-bottom:1px solid #2d2d38}
.modal-header h2{margin:0}.modal-close{background:transparent;border:none;color:#f4f1e8;font-size:1.4rem;cursor:pointer}
.modal-body{padding:1.5rem}.compare-table{width:100%;border-collapse:collapse;color:#d4cfbe}
.compare-table th,.compare-table td{padding:.75rem 1rem;border-bottom:1px solid #2d2d38;text-align:left;vertical-align:top}
.compare-table th:first-child{color:#c8a24a;font-weight:600;width:20%}`;
  document.head.appendChild(st);
  refresh();
})();
""", encoding="utf-8")

# ============ static/js/adventure.js ============
(JS/"adventure.js").write_text("""(function(){
  const root=document.getElementById('adventure'); if(!root) return;
  const steps=root.querySelectorAll('.adventure-step');
  const resultEl=document.getElementById('adventureResult');
  const resultText=document.getElementById('adventureText');
  const restartBtn=document.getElementById('adventureRestart');
  const answers={};

  function showStep(n){
    steps.forEach(s=>s.hidden=true);
    const step=root.querySelector(`[data-step-content="${n}"]`);
    if(step) step.hidden=false;
    root.dataset.step=String(n);
  }
  function buildRec(){
    const u=answers['1'], af=answers['2'], pr=answers['3'];
    let fac,prod,cons;
    if(u==='40k'){
      if(af==='orden'){fac='los Ultramarines';prod='Combat Patrol: Space Marines';cons='Versátil y perdonadora.';}
      else if(af==='caos'){fac='la Death Guard';prod='Combat Patrol: Death Guard';cons='Esquema fácil y ejército resistente.';}
      else {fac='los Tiránidos';prod='Caja Leviatán';cons='La puerta de entrada oficial al hobby.';}
    }else{
      if(af==='orden'){fac='los Stormcast Eternals';prod='Caja Skaventide';cons='Dos ejércitos en una caja.';}
      else if(af==='caos'){fac='los Skaven';prod='Caja Skaventide';cons='Muchas minis por euro.';}
      else {fac='los Orruk Warclans';prod='Combat Patrol: Orruk Warclans';cons='Cuerpo a cuerpo brutal.';}
    }
    const extra = pr==='barato'?'Búscala de segunda mano: ahorrarás un 30-40%.':pr==='alto'?'Añade una caja de pinturas Citadel (~60 €).':'';
    return `Te recomendamos empezar por ${fac}. Tu mejor compra es "${prod}". ${cons} ${extra}`;
  }
  function showResult(){
    steps.forEach(s=>s.hidden=true);
    resultEl.hidden=false;
    resultText.textContent=buildRec();
  }
  root.querySelectorAll('.option-card').forEach(b=>{
    b.addEventListener('click',()=>{
      const step=b.closest('[data-step-content]').dataset.stepContent;
      answers[step]=b.dataset.value;
      const next=b.dataset.next;
      if(next) showStep(next);
      else if(b.hasAttribute('data-finish')) showResult();
    });
  });
  if(restartBtn) restartBtn.addEventListener('click',()=>{
    Object.keys(answers).forEach(k=>delete answers[k]);
    resultEl.hidden=true; showStep(1);
  });
})();
""", encoding="utf-8")

# ============ static/js/timeline.js ============
(JS/"timeline.js").write_text("""(function(){
  document.querySelectorAll('.era').forEach(era=>{
    const events=era.querySelector('.era-events'); if(!events) return;
    const timeline=era.closest('.timeline');
    const first=timeline.querySelector('.era');
    if(era!==first){ events.hidden=true; era.setAttribute('aria-expanded','false'); }
    else era.setAttribute('aria-expanded','true');
    era.style.cursor='pointer'; era.setAttribute('role','button'); era.tabIndex=0;
    const toggle=()=>{
      const open=era.getAttribute('aria-expanded')==='true';
      era.setAttribute('aria-expanded',String(!open));
      events.hidden=open;
    };
    era.addEventListener('click',e=>{ if(!e.target.closest('.era-events')) toggle(); });
    era.addEventListener('keydown',e=>{ if(e.key==='Enter'||e.key===' '){ e.preventDefault(); toggle(); } });
  });
})();
""", encoding="utf-8")

# ============ static/js/quiz.js ============
(JS/"quiz.js").write_text("""(function(){
  const shareBtn=document.getElementById('shareResult'); if(!shareBtn) return;
  const primary=document.querySelector('.result-card:not(.result-card--alt)'); if(!primary) return;
  const name=primary.querySelector('.result-name')?.textContent||'';
  const motto=primary.querySelector('.result-motto')?.textContent||'';
  const shareText=`Mi facción en Warhammer es: ${name} — "${motto}"\\nDescubre la tuya en la Guía del Neófito.`;
  shareBtn.addEventListener('click',async()=>{
    if(navigator.share){ try{ await navigator.share({title:'Mi facción',text:shareText,url:location.href}); return; }catch{} }
    try{ await navigator.clipboard.writeText(shareText+'\\n'+location.href);
      const o=shareBtn.textContent; shareBtn.textContent='✓ Copiado'; shareBtn.disabled=true;
      setTimeout(()=>{shareBtn.textContent=o;shareBtn.disabled=false;},2200);
    }catch{}
  });
})();
""", encoding="utf-8")

# ============ static/js/glossary.js ============
(JS/"glossary.js").write_text("""(function(){
  if(location.pathname.startsWith('/glosario')) return;
  let map=null, tooltip=null;
  async function load(){ if(map) return map;
    try{ map = await (await fetch('/glosario/api')).json(); }catch{ map={}; }
    return map;
  }
  function createTooltip(){
    tooltip=document.createElement('div');
    tooltip.className='glossary-tooltip'; tooltip.id='glossary-tooltip';
    tooltip.hidden=true; document.body.appendChild(tooltip);
  }
  function show(t,a){
    tooltip.innerHTML=`<strong>${t.termino}</strong><p style="margin:.25rem 0 0">${t.definicion}</p>`;
    tooltip.hidden=false;
    const r=a.getBoundingClientRect(), tr=tooltip.getBoundingClientRect();
    let top=r.bottom+scrollY+8, left=r.left+scrollX+(r.width-tr.width)/2;
    if(left<8) left=8; if(left+tr.width>innerWidth-8) left=innerWidth-tr.width-8;
    tooltip.style.top=top+'px'; tooltip.style.left=left+'px';
  }
  function hide(){ if(tooltip) tooltip.hidden=true; }
  function escR(s){ return s.replace(/[.*+?^${}()|[\\]\\\\]/g,'\\\\$&'); }
  async function init(){
    createTooltip(); const m=await load(); if(!Object.keys(m).length) return;
    const sorted=Object.values(m).sort((a,b)=>b.termino.length-a.termino.length);
    const target=document.querySelector('main'); if(!target) return;
    const walker=document.createTreeWalker(target,NodeFilter.SHOW_TEXT,{
      acceptNode:n=>{
        if(!n.parentElement) return NodeFilter.FILTER_REJECT;
        const tag=n.parentElement.tagName.toLowerCase();
        if(['script','style','code','pre','a','button','input'].includes(tag)) return NodeFilter.FILTER_REJECT;
        if(n.parentElement.closest('.glossary-term,.glossary-tooltip')) return NodeFilter.FILTER_REJECT;
        return NodeFilter.FILTER_ACCEPT;
      }
    });
    const nodes=[]; while(walker.nextNode()) nodes.push(walker.currentNode);
    nodes.forEach(node=>{
      sorted.forEach(t=>{
        const re=new RegExp(`\\\\b${escR(t.termino)}\\\\b`,'gi');
        if(!re.test(node.nodeValue)) return;
        const parts=node.nodeValue.split(re); if(parts.length<=1) return;
        const frag=document.createDocumentFragment();
        parts.forEach((p,i)=>{
          if(p) frag.appendChild(document.createTextNode(p));
          if(i<parts.length-1){
            const sp=document.createElement('span');
            sp.className='glossary-term'; sp.tabIndex=0; sp.textContent=t.termino;
            sp.style.borderBottom='1px dotted currentColor'; sp.style.cursor='help';
            sp.addEventListener('mouseenter',()=>show(t,sp));
            sp.addEventListener('mouseleave',hide);
            sp.addEventListener('focus',()=>show(t,sp));
            sp.addEventListener('blur',hide);
            frag.appendChild(sp);
          }
        });
        node.replaceWith(frag);
      });
    });
  }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',init);
  else init();
})();
""", encoding="utf-8")

# ============ static/js/particles.js ============
(JS/"particles.js").write_text("""(function(){
  const canvas=document.getElementById('heroParticles'); if(!canvas) return;
  if(matchMedia('(prefers-reduced-motion: reduce)').matches){ canvas.style.display='none'; return; }
  const ctx=canvas.getContext('2d'); let W=0,H=0,particles=[],raf;
  function resize(){
    const r=canvas.getBoundingClientRect(), dpr=Math.min(devicePixelRatio||1,2);
    canvas.width=r.width*dpr; canvas.height=r.height*dpr;
    ctx.setTransform(dpr,0,0,dpr,0,0); W=r.width; H=r.height;
  }
  function mk(){ return {x:Math.random()*W,y:H+Math.random()*20,
    vx:(Math.random()-0.5)*0.4,vy:-(0.3+Math.random()*0.8),
    r:0.5+Math.random()*1.8,alpha:0.2+Math.random()*0.6,
    hue:Math.random()<0.7?45:20,life:0,maxLife:200+Math.random()*300}; }
  function init(){ resize(); particles=Array.from({length:Math.min(60,Math.floor(W*H/15000))},mk); }
  function tick(){
    ctx.clearRect(0,0,W,H);
    particles.forEach((p,i)=>{
      p.x+=p.vx; p.y+=p.vy; p.life++;
      const t=p.life/p.maxLife, fade=t<0.1?t/0.1:t>0.8?(1-t)/0.2:1;
      ctx.beginPath(); ctx.arc(p.x,p.y,p.r,0,Math.PI*2);
      ctx.fillStyle=`hsla(${p.hue},80%,65%,${p.alpha*fade})`;
      ctx.shadowColor=`hsla(${p.hue},80%,60%,${p.alpha*fade*0.8})`;
      ctx.shadowBlur=6; ctx.fill();
      if(p.y<-10||p.life>=p.maxLife) particles[i]=mk();
    });
    raf=requestAnimationFrame(tick);
  }
  const obs=new IntersectionObserver(es=>{
    es.forEach(e=>{ if(e.isIntersecting){ if(!raf) tick(); } else { if(raf){ cancelAnimationFrame(raf); raf=null; } } });
  },{threshold:0.05});
  addEventListener('resize',resize,{passive:true});
  init(); tick(); obs.observe(canvas.parentElement);
})();
""", encoding="utf-8")

# ============ static/js/tilt.js ============
(JS/"tilt.js").write_text("""(function(){
  if(matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  if(matchMedia('(hover: none)').matches) return;
  document.querySelectorAll('.card-flip,.universe-card,.book-card').forEach(el=>{
    let raf=null;
    el.addEventListener('mousemove',e=>{
      if(raf) cancelAnimationFrame(raf);
      raf=requestAnimationFrame(()=>{
        const r=el.getBoundingClientRect();
        const rx=((e.clientY-r.top-r.height/2)/r.height)*-4;
        const ry=((e.clientX-r.left-r.width/2)/r.width)*4;
        el.style.transform=`perspective(800px) rotateX(${rx}deg) rotateY(${ry}deg) translateY(-2px)`;
      });
    });
    el.addEventListener('mouseleave',()=>{ if(raf) cancelAnimationFrame(raf); el.style.transform=''; });
  });
})();
""", encoding="utf-8")

# ============ Actualizar app.js con versión completa ============
(JS/"app.js").write_text("""(function(){
  'use strict';
  const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;

  function initMobileNav(){
    const t=document.querySelector('.nav-toggle'), m=document.getElementById('nav-menu');
    if(!t||!m) return;
    t.addEventListener('click',()=>{
      const o=t.getAttribute('aria-expanded')==='true';
      t.setAttribute('aria-expanded',String(!o)); m.dataset.open=String(!o);
    });
    m.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{
      t.setAttribute('aria-expanded','false'); m.dataset.open='false';
    }));
    const cur=location.pathname;
    m.querySelectorAll('a').forEach(a=>{
      const h=a.getAttribute('href');
      if(h===cur||(cur.length>1&&h!=='/'&&cur.startsWith(h))) a.setAttribute('aria-current','page');
    });
  }

  function initReveal(){
    if(reducedMotion){ document.querySelectorAll('[data-reveal]').forEach(e=>e.classList.add('is-visible')); return; }
    const obs=new IntersectionObserver(es=>{
      es.forEach(e=>{ if(e.isIntersecting){ e.target.classList.add('is-visible'); obs.unobserve(e.target); } });
    },{threshold:0.15,rootMargin:'0px 0px -40px 0px'});
    document.querySelectorAll('[data-reveal]').forEach(e=>obs.observe(e));
  }

  function initCounters(){
    const cs=document.querySelectorAll('[data-count]'); if(!cs.length) return;
    const anim=el=>{
      const t=parseInt(el.dataset.count,10); if(!Number.isFinite(t)) return;
      const n=el.querySelector('.stat-num'); if(!n) return;
      const dur=1200, start=performance.now();
      const step=now=>{
        const p=Math.min(1,(now-start)/dur), e=1-Math.pow(1-p,3);
        n.textContent=Math.round(t*e); if(p<1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    };
    if(reducedMotion){ cs.forEach(c=>{ const n=c.querySelector('.stat-num'); if(n) n.textContent=c.dataset.count; }); return; }
    const obs=new IntersectionObserver((es,o)=>{ es.forEach(e=>{ if(e.isIntersecting){ anim(e.target); o.unobserve(e.target); } }); },{threshold:0.3});
    cs.forEach(c=>obs.observe(c));
  }

  function initParallax(){
    if(reducedMotion) return;
    const hero=document.querySelector('.hero[data-parallax]'); if(!hero) return;
    const c=hero.querySelector('.hero-content'); if(!c) return;
    let tick=false;
    addEventListener('scroll',()=>{
      if(!tick){ requestAnimationFrame(()=>{
        const s=scrollY;
        if(s<hero.offsetHeight){ c.style.transform=`translateY(${s*0.25}px)`; c.style.opacity=Math.max(0,1-s/hero.offsetHeight); }
        tick=false;
      }); tick=true; }
    },{passive:true});
  }

  function syncButtons(){
    if(!window.NeofitoStorage) return;
    const S=window.NeofitoStorage;
    document.querySelectorAll('[data-fav]').forEach(b=>{
      const s=b.dataset.fav;
      b.setAttribute('aria-pressed',String(S.isFavorite(s)));
      b.addEventListener('click',()=>{ S.toggleFavorite(s); b.setAttribute('aria-pressed',String(S.isFavorite(s))); });
    });
    document.querySelectorAll('[data-reading]').forEach(b=>{
      const s=b.dataset.reading, r=S.isReading(s);
      b.setAttribute('aria-pressed',String(r));
      b.textContent=r?'✓ En mi lista':'＋ Añadir a mi lista';
      b.addEventListener('click',()=>{
        const now=S.toggleReading(s);
        b.setAttribute('aria-pressed',String(now));
        b.textContent=now?'✓ En mi lista':'＋ Añadir a mi lista';
        updateReadingProgress();
      });
    });
    document.querySelectorAll('[data-compare]').forEach(b=>{
      const s=b.dataset.compare, list=S.getCompareList();
      b.setAttribute('aria-pressed',String(list.includes(s)));
      b.addEventListener('click',()=>{
        const added=S.addCompare(s);
        if(!added&&!list.includes(s)) alert('Solo puedes comparar hasta 3 facciones.');
        else S.removeCompare(s);
        document.dispatchEvent(new CustomEvent('neofito:compare-changed',{detail:{list:S.getCompareList()}}));
      });
    });
    updateReadingProgress();
  }

  function updateReadingProgress(){
    const bar=document.getElementById('readingProgress'); if(!bar) return;
    const S=window.NeofitoStorage, list=S.getReadingList();
    if(!list.length){ bar.hidden=true; return; }
    bar.hidden=false;
    const read=list.filter(s=>S.isRead&&S.isRead(s)).length;
    const pct=(read/list.length)*100;
    const f=document.getElementById('readingFill'), c=document.getElementById('readingCount');
    if(f) f.style.width=pct+'%';
    if(c) c.textContent=`${read} / ${list.length}`;
  }

  function boot(){
    initMobileNav(); initReveal(); initCounters(); initParallax(); syncButtons();
  }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',boot);
  else boot();
})();
""", encoding="utf-8")

# ============ Actualizar storage.js con API completa ============
(JS/"storage.js").write_text("""const NeofitoStorage = (() => {
  const P='neofito_', K={F:P+'favorites',R:P+'reading_list',RR:P+'reading_read',C:P+'compare_list'};
  const getA=k=>{ try{ return JSON.parse(localStorage.getItem(k)||'[]'); }catch{ return []; } };
  const setA=(k,a)=>{ try{ localStorage.setItem(k,JSON.stringify(a)); }catch{} };
  const toggle=(k,v)=>{ const a=getA(k), i=a.indexOf(v); if(i===-1) a.push(v); else a.splice(i,1); setA(k,a); return i===-1; };
  const remove=(k,v)=>setA(k,getA(k).filter(x=>x!==v));
  return {
    KEYS:K,
    getFavorites:()=>getA(K.F), toggleFavorite:s=>toggle(K.F,s), isFavorite:s=>getA(K.F).includes(s),
    getReadingList:()=>getA(K.R), toggleReading:s=>toggle(K.R,s), isReading:s=>getA(K.R).includes(s),
    markAsRead:s=>{ const r=getA(K.RR); if(!r.includes(s)) r.push(s); setA(K.RR,r); },
    unmarkAsRead:s=>remove(K.RR,s), isRead:s=>getA(K.RR).includes(s),
    getCompareList:()=>getA(K.C),
    addCompare:s=>{ const a=getA(K.C); if(a.includes(s)||a.length>=3) return false; a.push(s); setA(K.C,a); return true; },
    removeCompare:s=>remove(K.C,s), clearCompare:()=>setA(K.C,[]),
  };
})();
window.NeofitoStorage = NeofitoStorage;
""", encoding="utf-8")

print("Upgrade 6 aplicado: macros de Jinja + JS completo (filtros, comparador, timeline, quiz, adventure, partículas, glosario, tilt).")
print("Recarga la web con Ctrl+F5 para ver los cambios.")