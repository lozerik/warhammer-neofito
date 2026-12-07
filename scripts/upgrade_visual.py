"""Upgrade visual: escribe CSS completo + base.html + home.html + macros."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
CSS = BASE / "static" / "css"
TPL = BASE / "app" / "templates"
MAC = TPL / "macros"
MAC.mkdir(parents=True, exist_ok=True)

# ---------- main.css ----------
(CSS / "main.css").write_text("""
@import url('base.css');
@import url('layout.css');
@import url('components.css');
@import url('animations.css');
""", encoding="utf-8")

# ---------- base.css ----------
(CSS / "base.css").write_text("""
:root{
  --bg-0:#0c0c10;--bg-1:#14141a;--bg-2:#1a1a22;--bg-3:#22222c;
  --border:#2d2d38;--border-strong:#3d3d4a;
  --fg-0:#f4f1e8;--fg-1:#d4cfbe;--fg-2:#9a947e;--fg-muted:#6f6b5a;
  --gold:#c8a24a;--gold-dim:#8c6d2a;--red:#b33b3b;
  --accent:var(--gold);--accent-2:var(--gold-dim);
  --font-display:'Cinzel','Times New Roman',serif;
  --font-body:'Inter',system-ui,sans-serif;
  --space-1:.25rem;--space-2:.5rem;--space-3:.75rem;--space-4:1rem;--space-5:1.5rem;
  --space-6:2rem;--space-7:3rem;--space-8:4rem;--space-9:6rem;
  --radius-s:4px;--radius-m:8px;--radius-l:14px;
  --shadow-2:0 4px 12px rgba(0,0,0,.5);--shadow-3:0 12px 40px rgba(0,0,0,.65);
  --t-fast:120ms ease;--t-med:240ms ease;--t-slow:480ms ease;
  --container:1200px;--header-h:64px;
}
*,*::before,*::after{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg-0);color:var(--fg-0);font-family:var(--font-body);
  font-size:16px;line-height:1.6;-webkit-font-smoothing:antialiased;min-height:100vh}
img,svg{max-width:100%;display:block}
button{font:inherit;cursor:pointer}
input,select,textarea{font:inherit}
a{color:var(--accent);text-decoration:none}
a:hover{color:var(--fg-0);text-decoration:underline}
h1,h2,h3,h4{font-family:var(--font-display);font-weight:600;letter-spacing:.02em;
  line-height:1.25;color:var(--fg-0);margin:0 0 var(--space-4)}
h1{font-size:clamp(1.75rem,4vw,2.75rem)}
h2{font-size:clamp(1.4rem,3vw,2rem)}
h3{font-size:clamp(1.15rem,2vw,1.4rem)}
p{margin:0 0 var(--space-4);color:var(--fg-1)}
strong{color:var(--fg-0)}
ul,ol{padding-left:1.25rem;color:var(--fg-1)}
li{margin-bottom:var(--space-2)}
.skip-link{position:absolute;left:-9999px;top:0;z-index:9999;padding:.75rem 1rem;
  background:var(--gold);color:var(--bg-0);font-weight:600}
.skip-link:focus{left:var(--space-3);top:var(--space-3);outline:3px solid var(--fg-0)}
:where(a,button,input,select,textarea,[tabindex]):focus-visible{
  outline:2px solid var(--gold);outline-offset:3px;border-radius:var(--radius-s)}
.hp-field{position:absolute!important;left:-9999px;width:1px;height:1px;overflow:hidden}
.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;
  clip:rect(0 0 0 0);border:0}
""", encoding="utf-8")

# ---------- layout.css ----------
(CSS / "layout.css").write_text("""
.container{max-width:var(--container);margin-inline:auto;padding-inline:var(--space-4)}
.site-header{position:sticky;top:0;z-index:100;background:rgba(12,12,16,.85);
  backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);
  border-bottom:1px solid var(--border);height:var(--header-h)}
.header-inner{max-width:var(--container);margin-inline:auto;padding:0 var(--space-4);
  height:100%;display:flex;align-items:center;gap:var(--space-5)}
.brand{display:flex;align-items:center;gap:var(--space-2);color:var(--fg-0);
  font-family:var(--font-display);font-weight:600;letter-spacing:.05em;
  text-transform:uppercase;font-size:.9rem}
.brand:hover{color:var(--gold);text-decoration:none}
.brand-mark{display:inline-flex;align-items:center;justify-content:center;width:32px;height:32px;
  background:linear-gradient(135deg,var(--gold),var(--gold-dim));color:var(--bg-0);
  border-radius:var(--radius-s);font-weight:800}
.brand-text{white-space:nowrap}
.nav-toggle{display:none;margin-left:auto;width:40px;height:40px;background:transparent;
  border:1px solid var(--border);border-radius:var(--radius-s);position:relative}
.nav-toggle span{position:absolute;left:10px;right:10px;height:2px;background:var(--fg-0);
  transition:transform var(--t-med),top var(--t-med)}
.nav-toggle span:nth-child(1){top:12px}
.nav-toggle span:nth-child(2){top:19px}
.nav-toggle span:nth-child(3){top:26px}
.nav-toggle[aria-expanded="true"] span:nth-child(1){top:19px;transform:rotate(45deg)}
.nav-toggle[aria-expanded="true"] span:nth-child(2){opacity:0}
.nav-toggle[aria-expanded="true"] span:nth-child(3){top:19px;transform:rotate(-45deg)}
.nav-menu{display:flex;align-items:center;gap:var(--space-4);margin-left:auto}
.nav-menu a{color:var(--fg-1);font-size:.92rem;font-weight:500;padding:var(--space-2) 0;
  position:relative;transition:color var(--t-fast)}
.nav-menu a::after{content:'';position:absolute;left:0;right:0;bottom:-2px;height:2px;
  background:var(--gold);transform:scaleX(0);transform-origin:left;transition:transform var(--t-med)}
.nav-menu a:hover,.nav-menu a[aria-current="page"]{color:var(--fg-0);text-decoration:none}
.nav-menu a:hover::after,.nav-menu a[aria-current="page"]::after{transform:scaleX(1)}
.site-main{min-height:calc(100vh - var(--header-h) - 200px)}
.section{padding:var(--space-8) var(--space-4);max-width:var(--container);margin-inline:auto}
.section-alt{background:var(--bg-1);padding:var(--space-8) var(--space-4)}
.section-alt>*{max-width:var(--container);margin-inline:auto}
.section-narrow{max-width:820px}
.page-title{font-family:var(--font-display);text-transform:uppercase;letter-spacing:.08em;
  margin-bottom:var(--space-2)}
.section-title{position:relative;display:inline-block;margin-bottom:var(--space-5)}
.section-title::after{content:'';display:block;width:60px;height:3px;background:var(--accent);
  margin-top:var(--space-2)}
.section-sub{color:var(--fg-2);max-width:680px;margin-bottom:var(--space-6)}
.grid{display:grid;gap:var(--space-5)}
.grid-2{grid-template-columns:repeat(2,1fr)}
.grid-3{grid-template-columns:repeat(3,1fr)}
.grid-cards{grid-template-columns:repeat(auto-fill,minmax(260px,1fr))}
.site-footer{background:var(--bg-1);border-top:1px solid var(--border);
  padding:var(--space-7) var(--space-4);margin-top:var(--space-9)}
.footer-inner{max-width:var(--container);margin-inline:auto;display:flex;flex-direction:column;
  gap:var(--space-3);align-items:center;text-align:center}
.footer-disclaimer{color:var(--fg-2);font-size:.85rem;max-width:720px;margin:0}
.footer-meta{color:var(--fg-muted);font-size:.8rem;margin:0}
.footer-nav{display:flex;gap:var(--space-4);flex-wrap:wrap;justify-content:center}
.footer-nav a{font-size:.85rem}
@media (max-width:900px){.grid-2,.grid-3{grid-template-columns:1fr}}
@media (max-width:760px){
  .nav-toggle{display:block}
  .nav-menu{position:absolute;top:var(--header-h);left:0;right:0;background:var(--bg-1);
    border-bottom:1px solid var(--border);flex-direction:column;align-items:stretch;
    padding:var(--space-4);gap:var(--space-1);transform:translateY(-10px);opacity:0;
    pointer-events:none;transition:transform var(--t-med),opacity var(--t-med)}
  .nav-menu[data-open="true"]{transform:translateY(0);opacity:1;pointer-events:auto}
  .nav-menu a{padding:var(--space-3) var(--space-2);border-bottom:1px solid var(--border)}
  .nav-menu a:last-child{border-bottom:0}
  .brand-text{display:none}
}
""", encoding="utf-8")

# ---------- components.css ----------
(CSS / "components.css").write_text("""
.btn{display:inline-flex;align-items:center;gap:var(--space-2);padding:.7rem 1.3rem;
  border-radius:var(--radius-m);font-weight:600;font-size:.92rem;border:1px solid transparent;
  transition:transform var(--t-fast),background var(--t-med),color var(--t-med),
  border-color var(--t-med);text-decoration:none;white-space:nowrap}
.btn:hover{text-decoration:none;transform:translateY(-1px)}
.btn-primary{background:var(--accent);color:var(--bg-0);border-color:var(--accent)}
.btn-primary:hover{background:var(--fg-0);color:var(--bg-0);border-color:var(--fg-0)}
.btn-ghost{background:transparent;color:var(--fg-0);border-color:var(--border-strong)}
.btn-ghost:hover{border-color:var(--accent);color:var(--accent)}
.btn-lg{padding:.95rem 1.8rem;font-size:1rem}
.badge{display:inline-block;padding:.15rem .55rem;border-radius:999px;font-size:.72rem;
  font-weight:600;text-transform:uppercase;letter-spacing:.04em;background:var(--bg-3);
  color:var(--fg-1);border:1px solid var(--border)}
.badge--easy{background:rgba(63,127,63,.15);color:#6fce6f;border-color:#3a6a3a}
.badge--medium{background:rgba(200,162,74,.15);color:var(--gold);border-color:var(--gold-dim)}
.badge--hard{background:rgba(179,59,59,.15);color:#e07676;border-color:#8a2f2f}
.badge--40k{background:rgba(79,125,209,.15);color:#8ab3e6;border-color:#3a5a8a}
.badge--aos{background:rgba(106,183,255,.15);color:#a0d0ff;border-color:#3a6a8a}
.hero{position:relative;min-height:70vh;display:flex;align-items:center;justify-content:center;
  text-align:center;padding:var(--space-9) var(--space-4);overflow:hidden;
  background:radial-gradient(ellipse at top,rgba(200,162,74,.08),transparent 60%),
  linear-gradient(180deg,var(--bg-0),var(--bg-1))}
.hero-particles{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;opacity:.7}
.hero-content{position:relative;z-index:1;max-width:820px}
.hero-title{font-size:clamp(2rem,6vw,4rem);line-height:1.1;margin-bottom:var(--space-4);
  text-transform:uppercase;letter-spacing:.05em}
.hero-title span{display:block;color:var(--gold);font-style:italic;text-transform:none;
  letter-spacing:.02em}
.hero-sub{font-size:1.1rem;color:var(--fg-1);margin-bottom:var(--space-6)}
.hero-cta{display:flex;gap:var(--space-4);justify-content:center;flex-wrap:wrap}
.stats-bar{display:flex;justify-content:center;gap:var(--space-8);padding:var(--space-6) var(--space-4);
  background:var(--bg-1);border-top:1px solid var(--border);border-bottom:1px solid var(--border);
  flex-wrap:wrap}
.stat{display:flex;flex-direction:column;align-items:center;gap:var(--space-1)}
.stat-num{font-family:var(--font-display);font-size:2.5rem;font-weight:700;color:var(--gold);line-height:1}
.stat-label{font-size:.8rem;text-transform:uppercase;color:var(--fg-2);letter-spacing:.1em}
.universe-card{display:block;position:relative;padding:var(--space-6);border-radius:var(--radius-l);
  background:var(--bg-2);border:1px solid var(--border);color:var(--fg-0);overflow:hidden;
  transition:transform var(--t-med),border-color var(--t-med)}
.universe-card:hover{transform:translateY(-4px);border-color:var(--accent);text-decoration:none}
.universe-card h2,.universe-card h3{margin-bottom:var(--space-2)}
.universe-card p{color:var(--fg-1)}
.universe-tagline{color:var(--accent);font-style:italic;font-family:var(--font-display)}
.universe-period{display:inline-block;margin-top:var(--space-3);font-size:.8rem;color:var(--fg-2);
  text-transform:uppercase;letter-spacing:.1em}
.game-card{padding:var(--space-5);background:var(--bg-2);border:1px solid var(--border);
  border-radius:var(--radius-m);transition:border-color var(--t-med)}
.game-card:hover{border-color:var(--accent)}
.game-card h3{margin-bottom:var(--space-2)}
.game-type{color:var(--accent);font-size:.85rem;font-weight:500;margin-bottom:var(--space-3)}
.cta-banner{max-width:var(--container);margin:var(--space-8) auto;padding:var(--space-7);
  text-align:center;background:radial-gradient(ellipse at center,rgba(200,162,74,.1),transparent 70%),
  var(--bg-2);border:1px solid var(--border);border-radius:var(--radius-l)}
.cta-banner h2{margin-bottom:var(--space-3)}
""", encoding="utf-8")

# ---------- animations.css ----------
(CSS / "animations.css").write_text("""
.site-main{animation:page-fade-in .4s ease both}
@keyframes page-fade-in{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:translateY(0)}}
[data-reveal]{opacity:0;transform:translateY(20px);transition:opacity var(--t-slow),transform var(--t-slow)}
[data-reveal].is-visible{opacity:1;transform:translateY(0)}
@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{animation-duration:.01ms!important;animation-iteration-count:1!important;
    transition-duration:.01ms!important;scroll-behavior:auto!important}
  [data-reveal]{opacity:1;transform:none}
  .hero-particles{display:none}
  .site-main{animation:none}
}
""", encoding="utf-8")

# ---------- base.html ----------
(TPL / "base.html").write_text("""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#0c0c10">
  {% block meta %}{% endblock %}
  <title>{% block title %}Guía del Neófito de Warhammer{% endblock %}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{{ url_for('static', filename='css/main.css') }}">
  {% block styles %}{% endblock %}
</head>
<body>
  <a class="skip-link" href="#contenido">Saltar al contenido principal</a>
  <header class="site-header">
    <div class="header-inner">
      <a href="{{ url_for('core.home') }}" class="brand" aria-label="Inicio">
        <span class="brand-mark">&#9876;</span>
        <span class="brand-text">Guía del Neófito</span>
      </a>
      <button class="nav-toggle" aria-expanded="false" aria-controls="nav-menu" aria-label="Abrir menú">
        <span></span><span></span><span></span>
      </button>
      <nav id="nav-menu" class="nav-menu" aria-label="Navegación principal">
        <a href="{{ url_for('core.home') }}">{{ t('nav.inicio') }}</a>
        <a href="{{ url_for('universos.index') }}">{{ t('nav.universos') }}</a>
        <a href="{{ url_for('facciones.index') }}">{{ t('nav.facciones') }}</a>
        <a href="{{ url_for('libros.index') }}">{{ t('nav.libros') }}</a>
        <a href="{{ url_for('quiz.index') }}">{{ t('nav.quiz') }}</a>
        <a href="{{ url_for('empezar.index') }}">{{ t('nav.empezar') }}</a>
        <a href="{{ url_for('glosario.index') }}">{{ t('nav.glosario') }}</a>
        <a href="{{ url_for('cronologia.index') }}">Cronología</a>
      </nav>
    </div>
  </header>
  <main id="contenido" class="site-main">
    {% block content %}{% endblock %}
  </main>
  <footer class="site-footer">
    <div class="footer-inner">
      <p class="footer-disclaimer">{{ t('footer.disclaimer') }}</p>
      <p class="footer-meta">Los datos de precios y productos son orientativos. &copy; {{ anio }} — Hecho por y para neófitos.</p>
      <nav class="footer-nav" aria-label="Navegación de pie">
        <a href="{{ url_for('core.contact') }}">{{ t('nav.contacto') }}</a>
        <a href="{{ url_for('glosario.index') }}">Glosario</a>
        <a href="/sitemap.xml">Sitemap</a>
      </nav>
    </div>
  </footer>
  <script src="{{ url_for('static', filename='js/storage.js') }}" defer></script>
  <script src="{{ url_for('static', filename='js/app.js') }}" defer></script>
  {% block scripts %}{% endblock %}
</body>
</html>
""", encoding="utf-8")

# ---------- macros/seo.html ----------
(MAC / "seo.html").write_text("""{% macro meta(title, description, path) %}
  <meta name="description" content="{{ description }}">
  <meta property="og:title" content="{{ title }}">
  <meta property="og:description" content="{{ description }}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{{ request.host_url }}{{ path.lstrip('/') }}">
  <meta property="og:locale" content="es_ES">
  <meta name="twitter:card" content="summary">
{% endmacro %}
""", encoding="utf-8")

# ---------- macros/ui.html ----------
(MAC / "ui.html").write_text("""{% macro difficulty(dificultad) %}
  {% set niveles = {'principiante': ('Principiante','badge--easy'),
                    'medio': ('Intermedio','badge--medium'),
                    'avanzado': ('Avanzado','badge--hard')} %}
  {% set label, cls = niveles.get(dificultad, (dificultad, 'badge--medium')) %}
  <span class="badge {{ cls }}">{{ label }}</span>
{% endmacro %}
{% macro universe_badge(universo) %}
  {% if universo == '40k' %}<span class="badge badge--40k">Warhammer 40K</span>
  {% elif universo == 'aos' %}<span class="badge badge--aos">Age of Sigmar</span>
  {% elif universo == 'heresy' %}<span class="badge badge--40k">Herejía</span>
  {% elif universo == 'fantasy' %}<span class="badge badge--aos">Fantasy</span>{% endif %}
{% endmacro %}
{% macro fav_button(slug) %}
  <button class="btn-fav" data-fav="{{ slug }}" aria-pressed="false" aria-label="Marcar como favorita">
    <span aria-hidden="true">&#9733;</span>
  </button>
{% endmacro %}
{% macro compare_button(slug) %}
  <button class="btn-compare" data-compare="{{ slug }}" aria-pressed="false" aria-label="Añadir al comparador">&#8644; Comparar</button>
{% endmacro %}
{% macro reading_button(slug) %}
  <button class="btn-reading" data-reading="{{ slug }}" aria-pressed="false">Añadir a mi lista</button>
{% endmacro %}
{% macro faction_link(slug, nombre) %}
  <a href="{{ url_for('facciones.detail', slug=slug) }}" class="chip-link">{{ nombre }}</a>
{% endmacro %}
""", encoding="utf-8")

# ---------- macros/cards.html ----------
(MAC / "cards.html").write_text("""{% from 'macros/ui.html' import difficulty, universe_badge, fav_button, compare_button, reading_button %}
{% macro faction_card(fac) %}
  <article class="card-flip" data-faction="{{ fac.slug }}"
           style="--accent: {{ fac.color.accent if fac.color else '#c8a24a' }}">
    <div class="card-flip-inner">
      <div class="card-face card-front">
        <div class="card-banner" aria-hidden="true"></div>
        <h3 class="card-title">{{ fac.nombre }}</h3>
        <p class="card-motto">{{ fac.lema }}</p>
        <div class="card-meta">{{ universe_badge(fac.universo) }} {{ difficulty(fac.dificultad) }}</div>
        <p class="card-hint" aria-hidden="true">Pasa el cursor para ver más</p>
      </div>
      <div class="card-face card-back">
        <p class="card-lore">{{ fac.lore[:220] }}{% if fac.lore|length > 220 %}…{% endif %}</p>
        <div class="card-actions">
          <a href="{{ url_for('facciones.detail', slug=fac.slug) }}" class="btn btn-primary">Ver ficha</a>
          {{ fav_button(fac.slug) }}{{ compare_button(fac.slug) }}
        </div>
      </div>
    </div>
  </article>
{% endmacro %}
{% macro book_card(book) %}
  <article class="book-card" data-book="{{ book.slug }}">
    <div class="book-cover" aria-hidden="true"><span>{{ book.titulo[0] }}</span></div>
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

# ---------- core/home.html ----------
(TPL / "core" / "home.html").write_text("""{% extends 'base.html' %}
{% from 'macros/seo.html' import meta %}
{% block title %}Guía del Neófito de Warhammer — Empieza aquí{% endblock %}
{% block meta %}{{ meta('Guía del Neófito de Warhammer', 'La puerta de entrada al hobby de Warhammer.', request.path) }}{% endblock %}
{% block content %}
<section class="hero" data-parallax>
  <canvas class="hero-particles" id="heroParticles" aria-hidden="true"></canvas>
  <div class="hero-content">
    <h1 class="hero-title">La galaxia arde.<br><span>Tú decides de qué lado.</span></h1>
    <p class="hero-sub">Una guía clara para entrar en Warhammer sin perderte: facciones, libros, rutas y un quiz para encontrar tu bando.</p>
    <div class="hero-cta">
      <a href="{{ url_for('quiz.index') }}" class="btn btn-primary btn-lg">Hacer el quiz</a>
      <a href="{{ url_for('empezar.index') }}" class="btn btn-ghost btn-lg">Cómo empezar</a>
    </div>
  </div>
</section>
<section class="stats-bar" aria-label="Cifras de la guía">
  <div class="stat" data-count="{{ stats.total }}"><span class="stat-num">0</span><span class="stat-label">Facciones</span></div>
  <div class="stat" data-count="{{ stats.cuarenta_k }}"><span class="stat-num">0</span><span class="stat-label">En 40K</span></div>
  <div class="stat" data-count="{{ stats.aos }}"><span class="stat-num">0</span><span class="stat-label">En AoS</span></div>
</section>
<section class="section">
  <h2 class="section-title">Dos universos, una misma afición</h2>
  <div class="grid grid-2">
    {% for u in universes %}
      <a href="{{ url_for('universos.detail', slug=u.slug) }}" class="universe-card" style="--accent: {{ u.acento }}">
        <h3>{{ u.nombre }}</h3>
        <p class="universe-tagline">{{ u.eslogan }}</p>
        <p>{{ u.descripcion }}</p>
        <span class="universe-period">{{ u.periodo }}</span>
      </a>
    {% endfor %}
  </div>
</section>
<section class="section section-alt">
  <h2 class="section-title">Otras puertas de entrada</h2>
  <p class="section-sub">Si 40K o AoS no te encajan, hay juegos más pequeños y accesibles.</p>
  <div class="grid grid-3">
    {% for g in other_games %}
      <article class="game-card" style="--accent: {{ g.acento }}">
        <h3>{{ g.nombre }}</h3>
        <p class="game-type">{{ g.tipo }}</p>
        <p>{{ g.descripcion }}</p>
      </article>
    {% endfor %}
  </div>
</section>
<section class="section">
  <div class="cta-banner">
    <h2>¿No sabes qué facción es la tuya?</h2>
    <p>Nueve preguntas, dos recomendaciones y un enlace directo a tu ficha.</p>
    <a href="{{ url_for('quiz.index') }}" class="btn btn-primary btn-lg">Empezar el quiz</a>
  </div>
</section>
{% endblock %}
""", encoding="utf-8")

print("Upgrade visual aplicado: CSS completo + base.html + home.html + macros.")
print("Reinicia la app (python run.py) y recarga el navegador con Ctrl+F5.")