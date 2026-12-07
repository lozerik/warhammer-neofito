"""Rutas del glosario con filtros por universo, letra y categoría."""
from flask import Blueprint, abort, jsonify, render_template, request

from ..data_loader import get_glossary, get_glossary_map

glosario_bp = Blueprint("glosario", __name__, url_prefix="/glosario")


@glosario_bp.route("/")
def index():
    terminos = get_glossary()
    letra = (request.args.get("letra") or "").strip().upper() or None
    universo = request.args.get("universo") or None
    categoria = request.args.get("categoria") or None
    q = (request.args.get("q") or "").strip()

    filtrados = []
    for t in terminos:
        if letra and not t["termino"].upper().startswith(letra):
            continue
        if universo and universo not in t.get("universos", []):
            continue
        if categoria and t.get("categoria") != categoria:
            continue
        if q:
            haystack = f"{t['termino']} {t.get('definicion','')}".lower()
            if q.lower() not in haystack:
                continue
        filtrados.append(t)

    letras = sorted({t["termino"][0].upper() for t in terminos})
    universos = sorted({u for t in terminos for u in t.get("universos", [])})
    categorias = sorted({t.get("categoria", "") for t in terminos if t.get("categoria")})

    filtros_activos = {"letra": letra, "universo": universo, "categoria": categoria, "q": q}
    return render_template("glosario/index.html", terminos=filtrados,
                           letras=letras, universos=universos, categorias=categorias,
                           filtros_activos=filtros_activos, total=len(terminos))


@glosario_bp.route("/api")
def api():
    return jsonify(get_glossary_map())


@glosario_bp.route("/<slug>")
def detail(slug):
    m = get_glossary_map()
    t = m.get(slug)
    if not t:
        abort(404)
    # Renombrado: 'map' colisiona con el filtro integrado de Jinja2.
    return render_template("glosario/detail.html", term=t, glossary_map=m)
