(function(){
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
