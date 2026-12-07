"""Upgrade 2: plantillas completas + components.css completo."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
CSS = BASE / "static" / "css"
TPL = BASE / "app" / "templates"
for d in ["core","universos","facciones","libros","quiz","cronologia","glosario","empezar"]:
    (TPL / d).mkdir(parents=True, exist_ok=True)

# ================= components.css COMPLETO =================
(CSS / "components.css").write_text("""
.btn {
  display: inline-flex;
  align-items: center;
  gap: var(--space-2);
  padding: .7rem 1.3rem;
  border-radius: var(--radius-m);
  font-weight: 600;
  font-size: .92rem;
  border: 1px solid transparent;
  transition:
    transform var(--t-fast),
    background var(--t-med),
    color var(--t-med),
    border-color var(--t-med);
  text-decoration: none;
  white-space: nowrap;
}
.btn:hover{text-decoration:none;transform:translateY(-1px)}
.btn-primary{background:var(--accent);color:var(--bg-0);border-color:var(--accent)}
.btn-primary:hover{background:var(--fg-0);color:var(--bg-0);border-color:var(--fg-0)}
.btn-ghost{background:transparent;color:var(--fg-0);border-color:var(--border-strong)}
.btn-ghost:hover{border-color:var(--accent);color:var(--accent)}
.btn-lg{padding:.95rem 1.8rem;font-size:1rem}
.badge{display:inline-block;padding:.15rem .55rem;border-radius:999px;font-size:.72rem;font-weight:600;text-transform:uppercase;letter-spacing:.04em;background:var(--bg-3);color:var(--fg-1);border:1px solid var(--border)}
.badge--easy{background:rgba(63,127,63,.15);color:#6fce6f;border-color:#3a6a3a}
.badge--medium{background:rgba(200,162,74,.15);color:var(--gold);border-color:var(--gold-dim)}
.badge--hard{background:rgba(179,59,59,.15);color:#e07676;border-color:#8a2f2f}
.badge--40k{background:rgba(79,125,209,.15);color:#8ab3e6;border-color:#3a5a8a}
.badge--aos{background:rgba(106,183,255,.15);color:#a0d0ff;border-color:#3a6a8a}
.badge--group{background:rgba(200,162,74,.12);color:var(--gold);border-color:var(--gold-dim)}
.badge--level{background:rgba(159,176,200,.12);color:#aab9cf;border-color:#5a647a}
.hero{position:relative;min-height:70vh;display:flex;align-items:center;justify-content:center;text-align:center;padding:var(--space-9) var(--space-4);overflow:hidden;background:radial-gradient(ellipse at top,rgba(200,162,74,.08),transparent 60%),linear-gradient(180deg,var(--bg-0),var(--bg-1))}
.hero-particles{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;opacity:.7}
.hero-content{position:relative;z-index:1;max-width:820px}
.hero-title{font-size:clamp(2rem,6vw,4rem);line-height:1.1;margin-bottom:var(--space-4);text-transform:uppercase;letter-spacing:.05em}
.hero-title span{display:block;color:var(--gold);font-style:italic;text-transform:none;letter-spacing:.02em}
.hero-sub{font-size:1.1rem;color:var(--fg-1);margin-bottom:var(--space-6)}
.hero-cta{display:flex;gap:var(--space-4);justify-content:center;flex-wrap:wrap}
.stats-bar{display:flex;justify-content:center;gap:var(--space-8);padding:var(--space-6) var(--space-4);background:var(--bg-1);border-top:1px solid var(--border);border-bottom:1px solid var(--border);flex-wrap:wrap}
.stat{display:flex;flex-direction:column;align-items:center;gap:var(--space-1)}
.stat-num{font-family:var(--font-display);font-size:2.5rem;font-weight:700;color:var(--gold);line-height:1}
.stat-label{font-size:.8rem;text-transform:uppercase;color:var(--fg-2);letter-spacing:.1em}
.universe-card{display:block;position:relative;padding:var(--space-6);border-radius:var(--radius-l);background:var(--bg-2);border:1px solid var(--border);color:var(--fg-0);overflow:hidden;transition:transform var(--t-med),border-color var(--t-med)}
.universe-card:hover{transform:translateY(-4px);border-color:var(--accent);text-decoration:none}
.universe-card h2,.universe-card h3{margin-bottom:var(--space-2)}
.universe-card p{color:var(--fg-1)}
.universe-tagline{color:var(--accent);font-style:italic;font-family:var(--font-display)}
.universe-period{display:inline-block;margin-top:var(--space-3);font-size:.8rem;color:var(--fg-2);text-transform:uppercase;letter-spacing:.1em}
.game-card{padding:var(--space-5);background:var(--bg-2);border:1px solid var(--border);border-radius:var(--radius-m);transition:border-color var(--t-med)}
.game-card:hover{border-color:var(--accent)}
.game-card h3{margin-bottom:var(--space-2)}
.game-type{color:var(--accent);font-size:.85rem;font-weight:500;margin-bottom:var(--space-3)}
.game-for{font-size:.85rem;color:var(--fg-2)}
.game-diff{font-size:.8rem;color:var(--fg-muted);margin:0}
.cta-banner{max-width:var(--container);margin:var(--space-8) auto;padding:var(--space-7);text-align:center;background:radial-gradient(ellipse at center,rgba(200,162,74,.1),transparent 70%),var(--bg-2);border:1px solid var(--border);border-radius:var(--radius-l)}
.cta-banner h2{margin-bottom:var(--space-3)}
.card-flip{perspective:1200px;height:360px}
.card-flip-inner{position:relative;width:100%;height:100%;transition:transform .7s cubic-bezier(.25,.8,.25,1);transform-style:preserve-3d}
.card-flip:hover .card-flip-inner,.card-flip:focus-within .card-flip-inner{transform:rotateY(180deg)}
.card-face{position:absolute;inset:0;padding:var(--space-5);backface-visibility:hidden;-webkit-backface-visibility:hidden;border-radius:var(--radius-m);border:1px solid var(--border);display:flex;flex-direction:column;overflow:hidden}
.card-front{background:linear-gradient(160deg,color-mix(in srgb,var(--accent) 8%,var(--bg-2)),var(--bg-2))}
.card-back{background:var(--bg-1);transform:rotateY(180deg)}
.card-banner{position:absolute;inset:0;background:radial-gradient(ellipse at top right,color-mix(in srgb,var(--accent) 25%,transparent),transparent 60%);opacity:.5;pointer-events:none}
.card-title{font-family:var(--font-display);font-size:1.35rem;text-transform:uppercase;letter-spacing:.05em;margin-bottom:var(--space-2);position:relative}
.card-motto{font-style:italic;color:var(--accent);font-family:var(--font-display);font-size:.95rem;margin-bottom:var(--space-4);position:relative}
.card-lore{color:var(--fg-1);font-size:.9rem;line-height:1.55;flex:1;overflow:hidden}
.card-meta{display:flex;gap:var(--space-2);flex-wrap:wrap;margin-bottom:auto;position:relative}
.card-hint{font-size:.75rem;color:var(--fg-muted);text-transform:uppercase;letter-spacing:.1em;text-align:center;padding-top:var(--space-3);border-top:1px solid var(--border);position:relative}
.card-actions{display:flex;gap:var(--space-2);flex-wrap:wrap;align-items:center;margin-top:var(--space-4)}
.btn-fav,.btn-compare,.btn-reading{padding:.45rem .8rem;background:transparent;border:1px solid var(--border-strong);color:var(--fg-2);border-radius:var(--radius-m);font-size:.82rem;transition:all var(--t-med)}
.btn-fav:hover{color:var(--gold);border-color:var(--gold)}
.btn-fav[aria-pressed="true"]{color:var(--gold);background:rgba(200,162,74,.15);border-color:var(--gold)}
.btn-compare:hover{color:var(--accent);border-color:var(--accent)}
.btn-compare[aria-pressed="true"]{color:var(--accent);background:color-mix(in srgb,var(--accent) 15%,transparent);border-color:var(--accent)}
.btn-reading:hover{color:var(--fg-0);border-color:var(--fg-0)}
.btn-reading[aria-pressed="true"]{color:var(--gold);background:rgba(200,162,74,.15);border-color:var(--gold)}
.book-card{display:grid;grid-template-columns:90px 1fr;gap:var(--space-4);padding:var(--space-4);background:var(--bg-2);border:1px solid var(--border);border-radius:var(--radius-m);transition:border-color var(--t-med),transform var(--t-med)}
.book-card:hover{border-color:var(--accent);transform:translateY(-2px)}
.book-cover{width:90px;height:130px;border-radius:var(--radius-s);background:linear-gradient(160deg,var(--accent-2,var(--gold-dim)),var(--bg-3));display:flex;align-items:center;justify-content:center;font-family:var(--font-display);font-size:2.2rem;font-weight:700;color:var(--fg-0);box-shadow:var(--shadow-2)}
.book-cover span{pointer-events:none}
.book-cover--big{width:140px;height:200px;font-size:3rem}
.book-title{margin-bottom:var(--space-1);font-size:1.05rem}
.book-author{color:var(--fg-2);font-size:.85rem;margin:0 0 var(--space-1)}
.book-saga{color:var(--accent);font-size:.82rem;margin-bottom:var(--space-3)}
.book-detail{display:grid;grid-template-columns:140px 1fr;gap:var(--space-5);margin-bottom:var(--space-6)}
@media (max-width:600px){.book-detail{grid-template-columns:1fr}.book-card{grid-template-columns:80px 1fr}.book-cover{width:80px;height:115px;font-size:1.8rem}}
.filter-bar{display:flex;gap:var(--space-3);flex-wrap:wrap;padding:var(--space-4);background:var(--bg-1);border:1px solid var(--border);border-radius:var(--radius-m);margin-bottom:var(--space-6)}
.filter-bar input[type="search"],.filter-bar select{flex:1;min-width:140px;padding:.6rem .9rem;background:var(--bg-2);border:1px solid var(--border-strong);color:var(--fg-0);border-radius:var(--radius-m)}
.filter-bar input::placeholder{color:var(--fg-muted)}
.filter-bar select:focus,.filter-bar input:focus{border-color:var(--accent);outline:none}
.empty-state{padding:var(--space-8);text-align:center;color:var(--fg-muted);grid-column:1/-1}
.compare-tray{padding:var(--space-5);background:var(--bg-1);border:1px solid var(--accent);border-radius:var(--radius-m);margin-bottom:var(--space-6)}
.compare-tray[hidden]{display:none}
.compare-title{font-size:1rem;margin-bottom:var(--space-3);color:var(--accent);text-transform:uppercase;letter-spacing:.08em}
.compare-items{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--space-3);margin-bottom:var(--space-4)}
.compare-actions{display:flex;gap:var(--space-3);flex-wrap:wrap}
.faction-hero{padding:var(--space-8) var(--space-4);text-align:center;position:relative;overflow:hidden}
.faction-hero::before{content:'';position:absolute;inset:0;background:linear-gradient(180deg,transparent,rgba(12,12,16,.9))}
.faction-hero-content{position:relative;max-width:var(--container);margin-inline:auto}
.faction-motto{font-family:var(--font-display);font-style:italic;color:var(--fg-0);font-size:1.2rem;margin-bottom:var(--space-4)}
.subfaction-note{max-width:var(--container);margin:var(--space-5) auto;padding:var(--space-4);background:var(--bg-1);border-left:3px solid var(--accent);border-radius:var(--radius-s);font-style:italic}
.faction-lore{font-size:1.05rem;line-height:1.7;max-width:780px}
.panel{padding:var(--space-5);background:var(--bg-2);border:1px solid var(--border);border-radius:var(--radius-m)}
.panel h3{color:var(--accent);margin-bottom:var(--space-3);font-size:1rem;text-transform:uppercase;letter-spacing:.05em}
.panel ul{padding-left:1.1rem}
.budget{margin-top:var(--space-3);color:var(--fg-0)}
.budget-tips{font-size:.85rem;color:var(--fg-2)}
.tag-row{display:flex;gap:var(--space-2);flex-wrap:wrap}
.chip-link{display:inline-block;padding:.3rem .75rem;background:var(--bg-2);border:1px solid var(--border-strong);border-radius:999px;color:var(--fg-1);font-size:.85rem;transition:all var(--t-med)}
.chip-link:hover{background:var(--accent);color:var(--bg-0);border-color:var(--accent);text-decoration:none}
.form{display:flex;flex-direction:column;gap:var(--space-4);max-width:600px}
.form-field label{display:block;margin-bottom:var(--space-2);font-weight:500;color:var(--fg-0)}
.form-field input,.form-field textarea{width:100%;padding:.75rem .9rem;background:var(--bg-2);border:1px solid var(--border-strong);color:var(--fg-0);border-radius:var(--radius-m);transition:border-color var(--t-med)}
.form-field input:focus,.form-field textarea:focus{border-color:var(--accent);outline:none}
.form-error{color:#e07676;font-size:.85rem;margin:var(--space-1) 0 0}
.alert{padding:var(--space-4);border-radius:var(--radius-m);margin-bottom:var(--space-5)}
.alert-success{background:rgba(63,127,63,.15);border:1px solid #3a6a3a;color:#8fce8f}
.alert-error{background:rgba(179,59,59,.15);border:1px solid #8a2f2f;color:#f0a0a0}
.error-page{text-align:center;padding:var(--space-9) var(--space-4)}
.error-code{font-family:var(--font-display);font-size:clamp(5rem,20vw,10rem);font-weight:800;color:var(--gold);line-height:1;margin:0;text-shadow:0 0 40px rgba(200,162,74,.3)}
.reading-progress{display:flex;align-items:center;gap:var(--space-4);padding:var(--space-4);background:var(--bg-1);border:1px solid var(--accent);border-radius:var(--radius-m);margin-bottom:var(--space-6);flex-wrap:wrap}
.reading-progress[hidden]{display:none}
.reading-progress-label{font-weight:600;color:var(--accent);text-transform:uppercase;letter-spacing:.05em;font-size:.85rem}
.progress-bar{flex:1;min-width:200px;height:8px;background:var(--bg-3);border-radius:999px;overflow:hidden}
.progress-fill{display:block;height:100%;width:0%;background:var(--accent);transition:width var(--t-slow)}
.reading-progress-count{font-size:.85rem;color:var(--fg-2);font-variant-numeric:tabular-nums}
.route-card{display:block;padding:var(--space-5);background:var(--bg-2);border:1px solid var(--border);border-radius:var(--radius-m);transition:all var(--t-med);color:var(--fg-0)}
.route-card:hover{border-color:var(--accent);transform:translateY(-3px);text-decoration:none}
.route-card h3{margin-bottom:var(--space-2)}
.route-count{display:inline-block;margin-top:var(--space-3);font-size:.8rem;color:var(--accent);text-transform:uppercase;letter-spacing:.1em}
.route-list{list-style:none;padding:0}
.route-item{display:grid;grid-template-columns:50px 1fr;gap:var(--space-4);align-items:start;padding:var(--space-5) 0;border-bottom:1px solid var(--border)}
.route-order{font-family:var(--font-display);font-size:2rem;font-weight:700;color:var(--gold);text-align:center;line-height:1;padding-top:var(--space-3)}
.route-meta{color:var(--fg-2);font-size:.9rem}
.timeline{margin-bottom:var(--space-8)}
.timeline-title{font-size:1.5rem;text-transform:uppercase;letter-spacing:.08em;margin-bottom:var(--space-4);padding-bottom:var(--space-3);border-bottom:2px solid var(--border)}
.timeline-eras{list-style:none;padding:0;position:relative;padding-left:var(--space-6)}
.timeline-eras::before{content:'';position:absolute;left:10px;top:0;bottom:0;width:2px;background:var(--border)}
.era{position:relative;padding:var(--space-5);margin-bottom:var(--space-5);background:var(--bg-2);border:1px solid var(--border);border-left:3px solid var(--era-color,var(--accent));border-radius:var(--radius-m);transition:transform var(--t-med)}
.era::before{content:'';position:absolute;left:calc(-1*var(--space-6) - 1px);top:var(--space-5);width:14px;height:14px;border-radius:50%;background:var(--era-color,var(--accent));border:3px solid var(--bg-0)}
.era:hover{transform:translateX(4px)}
.era-name{margin-bottom:var(--space-1);color:var(--era-color,var(--accent))}
.era-period{font-size:.8rem;color:var(--fg-muted);text-transform:uppercase;letter-spacing:.1em;margin-bottom:var(--space-3)}
.era-summary{margin-bottom:var(--space-4)}
.era-events{list-style:none;padding:0;margin:0;border-top:1px solid var(--border);padding-top:var(--space-3)}
.era-event{padding:var(--space-2) 0}
.era-date{color:var(--accent);font-size:.85rem}
.glossary{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:var(--space-4);list-style:none;padding:0}
.glossary-item{padding:var(--space-4);background:var(--bg-2);border:1px solid var(--border);border-radius:var(--radius-m);transition:border-color var(--t-med)}
.glossary-item:hover{border-color:var(--accent)}
.glossary-item dt{font-family:var(--font-display);color:var(--accent);margin-bottom:var(--space-2);font-size:1.05rem}
.glossary-item dd{margin:0;color:var(--fg-1);font-size:.9rem}
.quiz-form{max-width:720px;margin-inline:auto}
.quiz-question{border:1px solid var(--border);border-radius:var(--radius-m);padding:var(--space-5);margin-bottom:var(--space-5);background:var(--bg-2)}
.quiz-question legend{font-family:var(--font-display);font-size:1.1rem;padding:0 var(--space-2);color:var(--fg-0)}
.quiz-options{display:flex;flex-direction:column;gap:var(--space-2);margin-top:var(--space-3)}
.quiz-option{display:block;padding:var(--space-3) var(--space-4);background:var(--bg-1);border:1px solid var(--border);border-radius:var(--radius-s);cursor:pointer;transition:all var(--t-med)}
.quiz-option:hover{border-color:var(--accent)}
.quiz-option:has(input:checked){background:color-mix(in srgb,var(--accent) 15%,var(--bg-1));border-color:var(--accent)}
.quiz-option input{margin-right:var(--space-3);accent-color:var(--accent)}
.result-card{padding:var(--space-6);background:var(--bg-2);border:2px solid var(--accent);border-radius:var(--radius-l);margin-bottom:var(--space-6);position:relative;overflow:hidden}
.result-card::before{content:'';position:absolute;inset:0;background:radial-gradient(ellipse at top right,color-mix(in srgb,var(--accent) 15%,transparent),transparent 70%);pointer-events:none}
.result-card>*{position:relative}
.result-name{font-size:2rem;margin-bottom:var(--space-2)}
.result-motto{font-family:var(--font-display);font-style:italic;color:var(--accent);font-size:1.1rem;margin-bottom:var(--space-4)}
.result-lore{max-width:680px}
.result-card--alt{border-style:dashed;border-color:var(--border-strong);padding:var(--space-4)}
.adventure{max-width:720px;margin-inline:auto}
.adventure-step{padding:var(--space-5);background:var(--bg-2);border:1px solid var(--border);border-radius:var(--radius-m)}
.adventure-step[hidden]{display:none}
.adventure-step h2{margin-bottom:var(--space-4)}
.option-card{padding:var(--space-4);background:var(--bg-1);border:1px solid var(--border);border-radius:var(--radius-m);text-align:left;display:flex;flex-direction:column;gap:var(--space-2);transition:all var(--t-med);color:var(--fg-0);width:100%}
.option-card:hover{border-color:var(--accent);transform:translateY(-2px)}
.option-card strong{color:var(--accent);font-family:var(--font-display);text-transform:uppercase;letter-spacing:.04em}
.option-card span{color:var(--fg-1);font-size:.9rem}
.adventure-result{padding:var(--space-6);background:radial-gradient(ellipse at center,rgba(200,162,74,.1),transparent 70%),var(--bg-2);border:2px solid var(--accent);border-radius:var(--radius-l);text-align:center}
.adventure-result[hidden]{display:none}
.adventure-result h2{color:var(--accent)}
.concept-list{list-style:none;padding:0;margin-top:var(--space-5);display:flex;flex-wrap:wrap;gap:var(--space-3)}
.concept-list li{padding:var(--space-2) var(--space-4);background:var(--bg-2);border:1px solid var(--border-strong);border-radius:999px;font-size:.85rem;color:var(--fg-1)}
""", encoding="utf-8")

# ================= universos/index.html =================
(TPL/"universos"/"index.html").write_text("""{% extends 'base.html' %}
{% from 'macros/seo.html' import meta %}
{% block title %}Universos — Guía del Neófito{% endblock %}
{% block meta %}{{ meta('Universos de Warhammer', 'Conoce los dos grandes universos.', request.path) }}{% endblock %}
{% block content %}
<section class="section">
  <h1 class="page-title">Los universos</h1>
  <p class="section-sub">Dos escenarios, dos tonos, un mismo hobby. Elige el que te llame.</p>
  <div class="grid grid-2">
    {% for u in universes %}
      <a href="{{ url_for('universos.detail', slug=u.slug) }}" class="universe-card" style="--accent: {{ u.acento }}">
        <h2>{{ u.nombre }}</h2>
        <p class="universe-tagline">{{ u.eslogan }}</p>
        <p>{{ u.descripcion }}</p>
        <span class="universe-period">{{ u.periodo }}</span>
      </a>
    {% endfor %}
  </div>
</section>
<section class="section section-alt">
  <h2 class="section-title">Otras puertas de entrada</h2>
  <div class="grid grid-3">
    {% for g in other_games %}
      <article class="game-card" style="--accent: {{ g.acento }}">
        <h3>{{ g.nombre }}</h3>
        <p class="game-type">{{ g.tipo }}</p>
        <p>{{ g.descripcion }}</p>
        <p class="game-for"><strong>Ideal para:</strong> {{ g.para_quien }}</p>
        <p class="game-diff">Dificultad: {{ g.dificultad }}</p>
      </article>
    {% endfor %}
  </div>
</section>
{% endblock %}
""", encoding="utf-8")

# ================= universos/detail.html =================
(TPL/"universos"/"detail.html").write_text("""{% extends 'base.html' %}
{% from 'macros/seo.html' import meta %}
{% from 'macros/cards.html' import faction_card %}
{% block title %}{{ universe.nombre }} — Guía del Neófito{% endblock %}
{% block meta %}{{ meta(universe.nombre, universe.descripcion, request.path) }}{% endblock %}
{% block content %}
<section class="section" style="--accent: {{ universe.acento }}">
  <h1 class="page-title">{{ universe.nombre }}</h1>
  <p class="universe-tagline">{{ universe.eslogan }}</p>
  <p class="section-sub">{{ universe.descripcion }}</p>
  <p class="universe-period">Ambientación: {{ universe.periodo }}</p>
  <ul class="concept-list">{% for c in universe.conceptos_clave %}<li>{{ c }}</li>{% endfor %}</ul>
</section>
<section class="section section-alt">
  <h2 class="section-title">Facciones de {{ universe.alias }}</h2>
  <div class="grid grid-cards">{% for fac in factions %}{{ faction_card(fac) }}{% endfor %}</div>
</section>
{% endblock %}
""", encoding="utf-8")

# ================= facciones/index.html =================
(TPL/"facciones"/"index.html").write_text("""{% extends 'base.html' %}
{% from 'macros/seo.html' import meta %}
{% from 'macros/cards.html' import faction_card %}
{% block title %}Facciones — Guía del Neófito{% endblock %}
{% block meta %}{{ meta('Todas las facciones de Warhammer', 'Explora, busca y compara todas las facciones.', request.path) }}{% endblock %}
{% block content %}
<section class="section">
  <h1 class="page-title">Todas las facciones</h1>
  <p class="section-sub">{{ stats.matrices }} facciones jugables y {{ stats.total }} entradas en total.</p>
  <form class="filter-bar" id="filterBar" method="get" action="{{ url_for('facciones.index') }}">
    <input type="search" name="q" id="filterQ" placeholder="Buscar por nombre o tono…" value="{{ filtros_activos.q or '' }}" aria-label="Buscar facciones">
    <select name="universo" aria-label="Filtrar por universo">
      <option value="">Todos los universos</option>
      <option value="40k" {% if filtros_activos.universo=='40k' %}selected{% endif %}>Warhammer 40K</option>
      <option value="aos" {% if filtros_activos.universo=='aos' %}selected{% endif %}>Age of Sigmar</option>
    </select>
    <select name="dificultad" aria-label="Filtrar por dificultad">
      <option value="">Cualquier dificultad</option>
      <option value="principiante" {% if filtros_activos.dificultad=='principiante' %}selected{% endif %}>Principiante</option>
      <option value="medio" {% if filtros_activos.dificultad=='medio' %}selected{% endif %}>Intermedio</option>
      <option value="avanzado" {% if filtros_activos.dificultad=='avanzado' %}selected{% endif %}>Avanzado</option>
    </select>
    <button type="submit" class="btn btn-ghost">Aplicar</button>
  </form>
  <div class="compare-tray" id="compareTray" hidden>
    <h2 class="compare-title">Comparador</h2>
    <div class="compare-items" id="compareItems"></div>
    <div class="compare-actions">
      <button class="btn btn-primary" id="compareRun">Comparar</button>
      <button class="btn btn-ghost" id="compareClear">Vaciar</button>
    </div>
  </div>
  <div class="grid grid-cards" id="factionGrid">
    {% for fac in factions %}{{ faction_card(fac) }}{% else %}<p class="empty-state">No hay facciones que coincidan.</p>{% endfor %}
  </div>
</section>
{% endblock %}
{% block scripts %}
<script src="{{ url_for('static', filename='js/filters.js') }}" defer></script>
<script src="{{ url_for('static', filename='js/compare.js') }}" defer></script>
{% endblock %}
""", encoding="utf-8")

# ================= facciones/detail.html =================
(TPL/"facciones"/"detail.html").write_text("""{% extends 'base.html' %}
{% from 'macros/seo.html' import meta %}
{% from 'macros/ui.html' import difficulty, universe_badge, fav_button, compare_button, faction_link %}
{% block title %}{{ fac.nombre }} — Guía del Neófito{% endblock %}
{% block meta %}{{ meta(fac.nombre, fac.lore, request.path) }}{% endblock %}
{% block content %}
<section class="faction-hero" style="--accent: {{ fac.color.accent }}; background-image: {{ fac.color.gradiente }}">
  <div class="faction-hero-content">
    <h1 class="page-title">{{ fac.nombre }}</h1>
    <p class="faction-motto">{{ fac.lema }}</p>
    <div class="card-meta" style="justify-content:center">
      {{ universe_badge(fac.universo) }} {{ difficulty(fac.dificultad) }}
      {% if fac.grupo %}<span class="badge badge--group">{{ fac.grupo }}</span>{% endif %}
    </div>
    <div class="card-actions" style="justify-content:center">{{ fav_button(fac.slug) }} {{ compare_button(fac.slug) }}</div>
  </div>
</section>
{% if fac.es_subfaccion %}
  <p class="subfaction-note">Subfacción de {{ faction_link(fac.matriz.slug, fac.matriz.nombre) }}. {% if fac.distintivo %}{{ fac.distintivo }}{% endif %}</p>
{% endif %}
<section class="section"><h2 class="section-title">Historia</h2><p class="faction-lore">{{ fac.lore }}</p></section>
<section class="section section-alt">
  <h2 class="section-title">Cómo se juega</h2>
  <p>{{ fac.estilo_juego }}</p>
  {% if fac.tono %}<div class="tag-row">{% for t in fac.tono %}<span class="badge">{{ t }}</span>{% endfor %}</div>{% endif %}
</section>
{% if fac.empezar %}
<section class="section">
  <h2 class="section-title">Cómo empezar con {{ fac.nombre }}</h2>
  <div class="grid grid-2">
    <div class="panel"><h3>Libros recomendados</h3><ul>{% for l in fac.empezar.libros %}<li>{{ l }}</li>{% endfor %}</ul></div>
    <div class="panel"><h3>Producto de inicio</h3><p>{{ fac.empezar.producto }}</p>
      {% if fac.empezar.presupuesto %}<p class="budget">Presupuesto orientativo: <strong>{{ fac.empezar.presupuesto.min }}–{{ fac.empezar.presupuesto.max }} {{ fac.empezar.presupuesto.moneda }}</strong></p>
      <ul class="budget-tips">{% for c in fac.empezar.presupuesto.consejos %}<li>{{ c }}</li>{% endfor %}</ul>{% endif %}</div>
    <div class="panel"><h3>Videojuegos</h3><ul>{% for v in fac.empezar.videojuegos %}<li>{{ v }}</li>{% endfor %}</ul></div>
    <div class="panel"><h3>Ruta de pintura</h3>
      {% if fac.empezar.pintura %}<p><strong>Esquema:</strong> {{ fac.empezar.pintura.esquema }}</p><p><strong>Primer modelo:</strong> {{ fac.empezar.pintura.primer_modelo }}</p>{% endif %}
      {% if fac.empezar.media %}<p><strong>También:</strong> {{ fac.empezar.media|join(' · ') }}</p>{% endif %}</div>
  </div>
</section>
{% endif %}
{% if fac.relacionadas %}
<section class="section section-alt"><h2 class="section-title">Facciones relacionadas</h2>
  <div class="tag-row">{% for slug in fac.relacionadas %}{{ faction_link(slug, slug.replace('-',' ').title()) }}{% endfor %}</div></section>
{% endif %}
{% if fac.subfacciones %}
<section class="section"><h2 class="section-title">Subfacciones</h2>
  <div class="tag-row">{% for slug in fac.subfacciones %}{{ faction_link(slug, slug.replace('-',' ').title()) }}{% endfor %}</div></section>
{% endif %}
{% endblock %}
""", encoding="utf-8")

# ================= libros/index.html =================
(TPL/"libros"/"index.html").write_text("""{% extends 'base.html' %}
{% from 'macros/seo.html' import meta %}
{% from 'macros/cards.html' import book_card %}
{% block title %}Biblioteca — Guía del Neófito{% endblock %}
{% block meta %}{{ meta('Biblioteca de libros de Warhammer', 'Explora y filtra los mejores libros.', request.path) }}{% endblock %}
{% block content %}
<section class="section">
  <h1 class="page-title">Biblioteca</h1>
  <p class="section-sub">Novelas y sagas recomendadas, con filtros por universo, saga y nivel.</p>
  <form class="filter-bar" method="get" action="{{ url_for('libros.index') }}">
    <input type="search" name="q" placeholder="Buscar título o autor…" value="{{ filtros_activos.q or '' }}" aria-label="Buscar libros">
    <select name="universo" aria-label="Filtrar por universo">
      <option value="">Todos</option>
      <option value="40k" {% if filtros_activos.universo=='40k' %}selected{% endif %}>40K</option>
      <option value="aos" {% if filtros_activos.universo=='aos' %}selected{% endif %}>AoS</option>
      <option value="heresy" {% if filtros_activos.universo=='heresy' %}selected{% endif %}>Herejía</option>
      <option value="fantasy" {% if filtros_activos.universo=='fantasy' %}selected{% endif %}>Fantasy</option>
    </select>
    <select name="nivel" aria-label="Filtrar por nivel">
      <option value="">Cualquier nivel</option>
      <option value="novato" {% if filtros_activos.nivel=='novato' %}selected{% endif %}>Novato</option>
      <option value="intermedio" {% if filtros_activos.nivel=='intermedio' %}selected{% endif %}>Intermedio</option>
      <option value="veterano" {% if filtros_activos.nivel=='veterano' %}selected{% endif %}>Veterano</option>
    </select>
    <select name="saga" aria-label="Filtrar por saga">
      <option value="">Todas las sagas</option>
      {% for s in sagas %}<option value="{{ s }}" {% if filtros_activos.saga==s %}selected{% endif %}>{{ s }}</option>{% endfor %}
    </select>
    <button type="submit" class="btn btn-ghost">Aplicar</button>
  </form>
  <div class="reading-progress" id="readingProgress" hidden>
    <span class="reading-progress-label">Tu lista de lectura</span>
    <div class="progress-bar"><span class="progress-fill" id="readingFill"></span></div>
    <span class="reading-progress-count" id="readingCount">0 / 0</span>
  </div>
  <div class="grid grid-cards" id="bookGrid">{% for book in books %}{{ book_card(book) }}{% else %}<p class="empty-state">No hay libros que coincidan.</p>{% endfor %}</div>
</section>
<section class="section section-alt">
  <h2 class="section-title">Rutas de lectura recomendadas</h2>
  <div class="grid grid-3">
    {% for r in rutas %}
      <a href="{{ url_for('libros.route_detail', rid=r.id) }}" class="route-card">
        <h3>{{ r.nombre }}</h3><p>{{ r.descripcion }}</p><span class="route-count">{{ r.libros|length }} libros</span>
      </a>
    {% endfor %}
  </div>
</section>
{% endblock %}
""", encoding="utf-8")

# ================= libros/detail.html =================
(TPL/"libros"/"detail.html").write_text("""{% extends 'base.html' %}
{% from 'macros/seo.html' import meta %}
{% from 'macros/ui.html' import universe_badge, reading_button, faction_link %}
{% block title %}{{ book.titulo }} — Guía del Neófito{% endblock %}
{% block meta %}{{ meta(book.titulo, book.sinopsis, request.path) }}{% endblock %}
{% block content %}
<section class="section section-narrow">
  <div class="book-detail">
    <div class="book-cover book-cover--big" aria-hidden="true"><span>{{ book.titulo[0] }}</span></div>
    <div>
      <h1 class="page-title">{{ book.titulo }}</h1>
      <p class="book-author">por {{ book.autor }}</p>
      <p class="book-saga">{{ book.saga }} {% if book.orden_en_saga %}· Nº {{ book.orden_en_saga }}{% endif %}</p>
      <div class="card-meta">{{ universe_badge(book.universo) }} <span class="badge badge--level">Nivel: {{ book.nivel }}</span></div>
      <div class="card-actions">{{ reading_button(book.slug) }}</div>
    </div>
  </div>
  <h2 class="section-title">Sinopsis</h2><p>{{ book.sinopsis }}</p>
  <h2 class="section-title">Por dónde empezar</h2><p>{{ book.donde_empezar }}</p>
  {% if book.facciones %}<h2 class="section-title">Facciones vinculadas</h2>
    <div class="tag-row">{% for slug in book.facciones %}{{ faction_link(slug, slug.replace('-',' ').title()) }}{% endfor %}</div>{% endif %}
</section>
{% endblock %}
""", encoding="utf-8")

# ================= libros/ruta.html =================
(TPL/"libros"/"ruta.html").write_text("""{% extends 'base.html' %}
{% from 'macros/seo.html' import meta %}
{% from 'macros/cards.html' import book_card %}
{% block title %}{{ route.nombre }} — Guía del Neófito{% endblock %}
{% block meta %}{{ meta(route.nombre, route.descripcion, request.path) }}{% endblock %}
{% block content %}
<section class="section section-narrow">
  <h1 class="page-title">{{ route.nombre }}</h1>
  <p class="section-sub">{{ route.descripcion }}</p>
  <p class="route-meta">Duración estimada: {{ route.duracion_estimada }}</p>
  <ol class="route-list">
    {% for book in books %}<li class="route-item"><span class="route-order">{{ loop.index }}</span>{{ book_card(book) }}</li>{% endfor %}
  </ol>
</section>
{% endblock %}
""", encoding="utf-8")

# ================= quiz/index.html =================
(TPL/"quiz"/"index.html").write_text("""{% extends 'base.html' %}
{% from 'macros/seo.html' import meta %}
{% block title %}Quiz: ¿Qué facción es la tuya?{% endblock %}
{% block meta %}{{ meta('¿Qué facción es la tuya?', 'Responde nueve preguntas y descubre tu facción.', request.path) }}{% endblock %}
{% block content %}
<section class="section section-narrow">
  <h1 class="page-title">{{ quiz.titulo }}</h1>
  <p class="section-sub">{{ quiz.intro }}</p>
  {% if error %}<div class="alert alert-error" role="alert">{{ error }}</div>{% endif %}
  <form method="post" action="{{ url_for('quiz.index') }}" class="quiz-form">
    {% for q in quiz.preguntas %}
      <fieldset class="quiz-question">
        <legend>{{ loop.index }}. {{ q.texto }}</legend>
        <div class="quiz-options">
          {% for r in q.respuestas %}
            <label class="quiz-option"><input type="radio" name="{{ q.id }}" value="{{ loop.index0 }}" required><span>{{ r.texto }}</span></label>
          {% endfor %}
        </div>
      </fieldset>
    {% endfor %}
    <button type="submit" class="btn btn-primary btn-lg">Ver mi facción</button>
  </form>
</section>
{% endblock %}
""", encoding="utf-8")

# ================= quiz/result.html =================
(TPL/"quiz"/"result.html").write_text("""{% extends 'base.html' %}
{% from 'macros/ui.html' import difficulty, universe_badge %}
{% block title %}Tu facción: {{ result.primary.nombre if result.primary else '—' }}{% endblock %}
{% block content %}
<section class="section section-narrow">
  <h1 class="page-title">Tu facción es…</h1>
  {% if result.primary %}
    <article class="result-card" style="--accent: {{ result.primary.color.accent }}">
      <h2 class="result-name">{{ result.primary.nombre }}</h2>
      <p class="result-motto">{{ result.primary.lema }}</p>
      <div class="card-meta">{{ universe_badge(result.primary.universo) }} {{ difficulty(result.primary.dificultad) }}</div>
      <p class="result-lore">{{ result.primary.lore }}</p>
      <div class="card-actions">
        <a href="{{ url_for('facciones.detail', slug=result.primary.slug) }}" class="btn btn-primary">Ver ficha completa</a>
        <button class="btn btn-ghost" id="shareResult">Compartir resultado</button>
      </div>
    </article>
  {% else %}<p>No hemos podido calcular un resultado. Prueba de nuevo.</p>{% endif %}
  {% if result.secondary %}
    <h2 class="section-title">Alternativa: {{ result.secondary.nombre }}</h2>
    <article class="result-card result-card--alt" style="--accent: {{ result.secondary.color.accent }}">
      <p class="result-motto">{{ result.secondary.lema }}</p>
      <div class="card-actions"><a href="{{ url_for('facciones.detail', slug=result.secondary.slug) }}" class="btn btn-ghost">Ver ficha</a></div>
    </article>
  {% endif %}
  <div class="card-actions"><a href="{{ url_for('quiz.index') }}" class="btn btn-ghost">Repetir el quiz</a></div>
</section>
{% endblock %}
{% block scripts %}<script src="{{ url_for('static', filename='js/quiz.js') }}" defer></script>{% endblock %}
""", encoding="utf-8")

# ================= cronologia/index.html =================
(TPL/"cronologia"/"index.html").write_text("""{% extends 'base.html' %}
{% from 'macros/seo.html' import meta %}
{% block title %}Cronología del lore{% endblock %}
{% block meta %}{{ meta('Cronología del lore de Warhammer', 'Los grandes puntos de inflexión.', request.path) }}{% endblock %}
{% block content %}
<section class="section">
  <h1 class="page-title">Cronología del lore</h1>
  <p class="section-sub">Los grandes puntos de inflexión de cada universo, era a era.</p>
  {% for linea in lineas %}
    <div class="timeline" data-timeline="{{ linea.id }}">
      <h2 class="timeline-title">{{ linea.nombre }}</h2>
      <p class="section-sub">{{ linea.intro }}</p>
      <ol class="timeline-eras">
        {% for era in linea.eras %}
          <li class="era" style="--era-color: {{ era.color }}">
            <h3 class="era-name">{{ era.nombre }}</h3>
            <p class="era-period">{{ era.periodo }}</p>
            <p class="era-summary">{{ era.resumen }}</p>
            <ul class="era-events">
              {% for ev in era.eventos %}
                <li class="era-event"><strong>{{ ev.titulo }}</strong> — <span class="era-date">{{ ev.fecha }}</span><p>{{ ev.texto }}</p></li>
              {% endfor %}
            </ul>
          </li>
        {% endfor %}
      </ol>
    </div>
  {% endfor %}
</section>
{% endblock %}
{% block scripts %}<script src="{{ url_for('static', filename='js/timeline.js') }}" defer></script>{% endblock %}
""", encoding="utf-8")

# ================= glosario/index.html =================
(TPL/"glosario"/"index.html").write_text("""{% extends 'base.html' %}
{% from 'macros/seo.html' import meta %}
{% block title %}Glosario — Guía del Neófito{% endblock %}
{% block meta %}{{ meta('Glosario de Warhammer', 'Los términos esenciales explicados sin jerga.', request.path) }}{% endblock %}
{% block content %}
<section class="section">
  <h1 class="page-title">Glosario</h1>
  <p class="section-sub">Los términos que verás una y otra vez, explicados sin jerga.</p>
  <dl class="glossary">
    {% for t in terminos %}
      <div class="glossary-item" id="term-{{ t.slug }}"><dt>{{ t.termino }}</dt><dd>{{ t.definicion }}</dd></div>
    {% endfor %}
  </dl>
</section>
{% endblock %}
""", encoding="utf-8")

# ================= empezar/index.html =================
(TPL/"empezar"/"index.html").write_text("""{% extends 'base.html' %}
{% from 'macros/seo.html' import meta %}
{% block title %}Cómo empezar — Guía del Neófito{% endblock %}
{% block meta %}{{ meta('Cómo empezar en Warhammer', 'Una mini-guía de tres pasos para tu primera compra.', request.path) }}{% endblock %}
{% block content %}
<section class="section section-narrow">
  <h1 class="page-title">Cómo empezar</h1>
  <p class="section-sub">Tres pasos para elegir tu primera compra sin perderte.</p>
  <div class="adventure" id="adventure" data-step="1">
    <div class="adventure-step" data-step-content="1">
      <h2>Paso 1 · Elige tu universo</h2>
      <div class="grid grid-2">
        {% for u in universes %}<button class="option-card" data-value="{{ u.id }}" data-next="2"><strong>{{ u.nombre }}</strong><span>{{ u.eslogan }}</span></button>{% endfor %}
      </div>
    </div>
    <div class="adventure-step" data-step-content="2" hidden>
      <h2>Paso 2 · ¿Qué te atrae más?</h2>
      <div class="grid grid-3">
        <button class="option-card" data-value="orden" data-next="3"><strong>Orden y héroes</strong></button>
        <button class="option-card" data-value="caos" data-next="3"><strong>Caos y oscuridad</strong></button>
        <button class="option-card" data-value="xenos" data-next="3"><strong>Alienígenas</strong></button>
      </div>
    </div>
    <div class="adventure-step" data-step-content="3" hidden>
      <h2>Paso 3 · ¿Cuánto quieres invertir?</h2>
      <div class="grid grid-3">
        <button class="option-card" data-value="barato" data-finish><strong>Ajustado</strong></button>
        <button class="option-card" data-value="medio" data-finish><strong>Medio</strong></button>
        <button class="option-card" data-value="alto" data-finish><strong>Amplio</strong></button>
      </div>
    </div>
    <div class="adventure-result" id="adventureResult" hidden>
      <h2>Tu primera compra recomendada</h2>
      <p id="adventureText"></p>
      <a href="{{ url_for('facciones.index') }}" class="btn btn-primary">Ver facciones</a>
      <button class="btn btn-ghost" id="adventureRestart">Empezar de nuevo</button>
    </div>
  </div>
</section>
{% endblock %}
{% block scripts %}<script src="{{ url_for('static', filename='js/adventure.js') }}" defer></script>{% endblock %}
""", encoding="utf-8")

# ================= core/contact.html =================
(TPL/"core"/"contact.html").write_text("""{% extends 'base.html' %}
{% from 'macros/seo.html' import meta %}
{% block title %}Contacto — Guía del Neófito{% endblock %}
{% block meta %}{{ meta('Contacto', 'Envíanos sugerencias o errores.', request.path) }}{% endblock %}
{% block content %}
<section class="section section-narrow">
  <h1 class="page-title">Contacto y sugerencias</h1>
  {% if enviado %}
    <div class="alert alert-success" role="status">Gracias por tu mensaje. Lo leeremos tan pronto como podamos.</div>
  {% else %}
    <p class="section-sub">¿Ves un error, falta una facción o quieres proponer algo? Escríbenos.</p>
    <form method="post" action="{{ url_for('core.contact') }}" class="form" novalidate>
      <div class="form-field"><label for="nombre">Nombre</label>
        <input type="text" id="nombre" name="nombre" required value="{{ request.form.get('nombre','') }}">
        {% if errors.nombre %}<p class="form-error">{{ errors.nombre }}</p>{% endif %}</div>
      <div class="form-field"><label for="email">Correo electrónico</label>
        <input type="email" id="email" name="email" required value="{{ request.form.get('email','') }}">
        {% if errors.email %}<p class="form-error">{{ errors.email }}</p>{% endif %}</div>
      <div class="form-field"><label for="mensaje">Mensaje</label>
        <textarea id="mensaje" name="mensaje" rows="6" required>{{ request.form.get('mensaje','') }}</textarea>
        {% if errors.mensaje %}<p class="form-error">{{ errors.mensaje }}</p>{% endif %}</div>
      <div class="hp-field" aria-hidden="true"><label for="website">No rellenar</label>
        <input type="text" id="website" name="website" tabindex="-1" autocomplete="off"></div>
      <button type="submit" class="btn btn-primary">Enviar mensaje</button>
    </form>
  {% endif %}
</section>
{% endblock %}
""", encoding="utf-8")

# ================= core/404.html y 500.html =================
(TPL/"core"/"404.html").write_text("""{% extends 'base.html' %}
{% block title %}404 — Página perdida en la Disformidad{% endblock %}
{% block content %}
<section class="section section-narrow error-page">
  <p class="error-code">404</p>
  <h1 class="page-title">Perdido en la Disformidad</h1>
  <p class="section-sub">La página que buscas ha caído en el Ojo del Terror.</p>
  <div class="hero-cta">
    <a href="{{ url_for('core.home') }}" class="btn btn-primary">Volver al inicio</a>
    <a href="{{ url_for('facciones.index') }}" class="btn btn-ghost">Ver facciones</a>
  </div>
</section>
{% endblock %}
""", encoding="utf-8")

(TPL/"core"/"500.html").write_text("""{% extends 'base.html' %}
{% block title %}500 — Fallo del Trono Dorado{% endblock %}
{% block content %}
<section class="section section-narrow error-page">
  <p class="error-code">500</p>
  <h1 class="page-title">Fallo del Trono Dorado</h1>
  <p class="section-sub">Algo se ha roto en el Astronomicón. Inténtalo de nuevo en unos instantes.</p>
  <div class="hero-cta"><a href="{{ url_for('core.home') }}" class="btn btn-primary">Volver al inicio</a></div>
</section>
{% endblock %}
""", encoding="utf-8")

print("Upgrade 2 aplicado: todas las plantillas + components.css completo.")
print("Reinicia (python run.py) y recarga con Ctrl+F5.")