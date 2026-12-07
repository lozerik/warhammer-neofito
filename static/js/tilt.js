(function(){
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
