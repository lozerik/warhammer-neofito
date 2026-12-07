"""Escribe static/css/immersive.css con el contenido completo de la Fase 6.5.
Uso: python scripts/fix_immersive_css.py
"""
from pathlib import Path

CSS = '''
/* immersive.css — Capa de inmersión global. */

:root{
  --imm-strength:.75;
}

/* Canvas ambiental: overlay por encima del fondo, bajo modales */
#ambientCanvas{
  position:fixed; inset:0; width:100%; height:100%;
  z-index:3; pointer-events:none;
  mix-blend-mode:screen;
  opacity:var(--imm-strength);
}

/* Fondo base con profundidad */
body{
  background:
    radial-gradient(1200px 600px at 80% -10%, rgba(200,162,74,.06), transparent 60%),
    radial-gradient(1000px 500px at 10% 110%, rgba(106,183,255,.05), transparent 60%),
    var(--bg-0);
}

/* Título del hero legible con glow */
.hero-title{
  color:var(--fg-0);
  text-shadow:0 0 24px rgba(200,162,74,.35), 0 2px 6px rgba(0,0,0,.6);
  animation:titleIn .9s cubic-bezier(.2,.8,.2,1) both;
}
.hero-title span{
  color:var(--gold);
  text-shadow:0 0 30px rgba(200,162,74,.5);
  animation:titleIn .9s .22s cubic-bezier(.2,.8,.2,1) both;
}
@keyframes titleIn{
  from{opacity:0; transform:translateY(28px); filter:blur(8px); letter-spacing:.18em}
  to{opacity:1; transform:none; filter:blur(0); letter-spacing:.05em}
}

/* Títulos de sección: color sólido + subrayado con brillo */
.section-title{ color:var(--fg-0); position:relative; }
.section-title::after{
  content:""; display:block; width:64px; height:3px; margin-top:.5rem;
  background:linear-gradient(90deg,var(--accent),transparent);
  background-size:200% 100%;
  animation:sheen 3.5s linear infinite;
  border-radius:2px;
}
@keyframes sheen{to{background-position:200% 0}}

/* Revelado por scroll en toda la página (lo activa motion.js) */
.m-reveal{opacity:0; transform:translateY(26px); transition:opacity .7s ease, transform .7s cubic-bezier(.2,.8,.2,1)}
.m-reveal.m-in{opacity:1; transform:none}
.m-reveal-left{opacity:0; transform:translateX(-30px); transition:opacity .7s ease, transform .7s cubic-bezier(.2,.8,.2,1)}
.m-reveal-left.m-in{opacity:1; transform:none}

/* Spotlight que sigue al ratón */
.spot{position:relative; overflow:hidden}
.spot::before{
  content:""; position:absolute; inset:0; pointer-events:none; z-index:1;
  background:radial-gradient(320px circle at var(--mx,50%) var(--my,50%),
             color-mix(in srgb,var(--accent,#c8a24a) 16%,transparent), transparent 65%);
  opacity:0; transition:opacity .3s ease;
}
.spot:hover::before, .spot:focus-within::before{opacity:1}
.spot::after{
  content:""; position:absolute; inset:0; pointer-events:none; z-index:1;
  border-radius:inherit;
  box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--accent,#c8a24a) 0%,transparent);
  transition:box-shadow .3s ease;
}
.spot:hover::after{box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--accent,#c8a24a) 45%,transparent)}

/* Transición de cambio de página */
#pageTransition{
  position:fixed; inset:0; z-index:2000; pointer-events:none;
  background:radial-gradient(ellipse at center, rgba(200,162,74,.12), var(--bg-0) 70%);
  opacity:0; transition:opacity .5s ease;
}
#pageTransition.pt-out{opacity:1; pointer-events:auto}
#pageTransition.pt-in{opacity:0}

/* Cinemática procedural (el "video" generado) */
.cine-wrap{position:relative; border:1px solid var(--border); border-radius:var(--radius-m); overflow:hidden; background:var(--bg-1)}
.cine-canvas{display:block; width:100%; aspect-ratio:21/9; background:#05050a}
.cine-caption{position:absolute; left:0; right:0; bottom:0; padding:.6rem .9rem; font-size:.78rem; color:var(--fg-2); background:linear-gradient(transparent, rgba(0,0,0,.7)); display:flex; justify-content:space-between; gap:1rem; flex-wrap:wrap}

/* Facade de video YouTube (lazy) */
.video-facade{position:relative; display:block; width:100%; aspect-ratio:16/9; border:1px solid var(--border); border-radius:var(--radius-m); overflow:hidden; background:linear-gradient(160deg,var(--bg-2),var(--bg-1)); cursor:pointer}
.video-facade .vf-poster{position:absolute; inset:0; display:flex; align-items:center; justify-content:center; flex-direction:column; gap:.75rem; color:var(--fg-1); background:radial-gradient(ellipse at center, color-mix(in srgb,var(--accent,#c8a24a) 12%,transparent), transparent 70%)}
.video-facade .vf-play{width:64px;height:64px;border-radius:50%;background:var(--accent,#c8a24a);color:var(--bg-0);display:flex;align-items:center;justify-content:center;font-size:1.4rem;animation:playPulse 2.2s infinite}
@keyframes playPulse{0%{box-shadow:0 0 0 0 color-mix(in srgb,var(--accent,#c8a24a) 40%,transparent)}70%{box-shadow:0 0 0 18px transparent}100%{box-shadow:0 0 0 0 transparent}}
.video-facade iframe{position:absolute; inset:0; width:100%; height:100%; border:0}

/* Hero: capas de niebla con parallax */
.hero-cine{position:relative; overflow:hidden}
.hero-layer{position:absolute; inset:-10%; pointer-events:none; will-change:transform}
.hero-layer--fog{
  background:
    radial-gradient(55% 40% at 22% 78%, rgba(200,162,74,.12), transparent 70%),
    radial-gradient(45% 35% at 78% 22%, rgba(106,183,255,.10), transparent 70%);
  animation:fogDrift 24s ease-in-out infinite alternate;
}
@keyframes fogDrift{from{transform:translate3d(-3%,2%,0) scale(1.05)}to{transform:translate3d(3%,-2%,0) scale(1.12)}}

/* Glow en CTAs */
.btn-primary{position:relative}
.btn-primary:hover{box-shadow:0 0 0 1px var(--accent), 0 6px 24px color-mix(in srgb,var(--accent) 35%,transparent); transform:translateY(-2px)}

/* Banner disclaimer */
.disclaimer-bar{position:fixed; left:0; right:0; bottom:0; z-index:1500; background:var(--bg-1); border-top:2px solid var(--accent); padding:.9rem 1.25rem; display:flex; gap:1rem; align-items:center; justify-content:space-between; flex-wrap:wrap; box-shadow:0 -8px 30px rgba(0,0,0,.5)}
.disclaimer-bar p{margin:0; font-size:.85rem; color:var(--fg-1); max-width:70ch}
.disclaimer-bar[hidden]{display:none}

/* Accesibilidad */
@media (prefers-reduced-motion: reduce){
  #ambientCanvas{display:none}
  #pageTransition{display:none}
  .m-reveal,.m-reveal-left{opacity:1; transform:none; transition:none}
  .hero-title,.hero-title span{animation:none}
  .section-title::after{animation:none}
  .hero-layer--fog{animation:none}
  .video-facade .vf-play{animation:none}
  .spot::before{opacity:0}
}
'''

dest = Path(__file__).resolve().parent.parent / "static" / "css" / "immersive.css"
dest.parent.mkdir(parents=True, exist_ok=True)
dest.write_text(CSS.strip() + "\n", encoding="utf-8")
print(f"OK: {dest} escrito ({len(CSS)} caracteres).")