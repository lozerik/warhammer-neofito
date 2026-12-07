"""SEO: /sitemap.xml y /robots.txt generados al vuelo a partir de los JSON,
de modo que cualquier ficha nueva aparece sin tocar nada más."""
from flask import Blueprint, current_app, render_template, url_for

from ..data_loader import get_all_factions_raw, get_books, get_glossary, get_reading_routes, get_universes

seo_bp = Blueprint("seo", __name__)

# Páginas fijas (endpoint de Flask) que van al sitemap, en orden de importancia.
_PAGINAS_FIJAS = (
    "core.home", "universos.index", "facciones.index", "libros.index", "quiz.index",
    "empezar.index", "cronologia.index", "glosario.index", "killteam.index", "core.contact",
)


def sitemap_urls():
    """Lista de URLs absolutas del sitio: páginas fijas y todas las fichas."""
    urls = [url_for(ep, _external=True) for ep in _PAGINAS_FIJAS]
    urls += [url_for("universos.detail", slug=u["slug"], _external=True) for u in get_universes()]
    urls += [url_for("facciones.detail", slug=f["slug"], _external=True) for f in get_all_factions_raw()]
    urls += [url_for("libros.detail", slug=b["slug"], _external=True) for b in get_books()]
    urls += [url_for("libros.route_detail", rid=r["id"], _external=True) for r in get_reading_routes()]
    urls += [url_for("glosario.detail", slug=t["slug"], _external=True) for t in get_glossary()]
    return urls


@seo_bp.route("/sitemap.xml")
def sitemap():
    xml = render_template("seo/sitemap.xml", urls=sitemap_urls())
    return current_app.response_class(xml, mimetype="application/xml")


@seo_bp.route("/robots.txt")
def robots():
    # Los endpoints JSON (/…/api…) no aportan nada a un buscador.
    apis = sorted({r.rule for r in current_app.url_map.iter_rules() if "/api" in r.rule and "<" not in r.rule})
    lineas = ["User-agent: *", *(f"Disallow: {ruta}" for ruta in apis), "",
              f"Sitemap: {url_for('seo.sitemap', _external=True)}", ""]
    return current_app.response_class("\n".join(lineas), mimetype="text/plain")
