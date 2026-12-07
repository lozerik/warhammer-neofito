(function(){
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
      if(!b.dataset.bound){ b.dataset.bound='1';
        b.addEventListener('click',()=>{ S.toggleFavorite(s); b.setAttribute('aria-pressed',String(S.isFavorite(s))); }); }
    });
    document.querySelectorAll('[data-reading]').forEach(b=>{
      const s=b.dataset.reading, r=S.isReading(s);
      b.setAttribute('aria-pressed',String(r));
      b.textContent=r?'✓ En mi lista':'＋ Añadir a mi lista';
      if(!b.dataset.bound){ b.dataset.bound='1';
        b.addEventListener('click',()=>{
          const now=S.toggleReading(s);
          b.setAttribute('aria-pressed',String(now));
          b.textContent=now?'✓ En mi lista':'＋ Añadir a mi lista';
          updateReadingProgress();
        }); }
    });
    document.querySelectorAll('[data-compare]').forEach(b=>{
      const s=b.dataset.compare, list=S.getCompareList();
      b.setAttribute('aria-pressed',String(list.includes(s)));
      if(!b.dataset.bound){ b.dataset.bound='1';
        b.addEventListener('click',()=>{
          const added=S.addCompare(s);
          if(!added&&!list.includes(s)) alert('Solo puedes comparar hasta 3 facciones.');
          else S.removeCompare(s);
          document.dispatchEvent(new CustomEvent('neofito:compare-changed',{detail:{list:S.getCompareList()}}));
        }); }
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
  // Expuesto para que filters.js re-enganche botones de tarjetas dinámicas.
  window.NeofitoSyncButtons = syncButtons;

  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',boot);
  else boot();
})();