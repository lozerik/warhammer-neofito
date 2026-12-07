"""Rutas de facciones: listado, ficha y API de faceted search."""
from flask import Blueprint, abort, jsonify, render_template, request

from ..data_loader import (
    get_all_factions_raw,
    get_books,
    get_faction_options,
    get_faction_stats,
    get_factions,
    resolve_faction,
)
from ..facets import compute_faction_facets

facciones_bp = Blueprint("facciones", __name__, url_prefix="/facciones")


def _leer_filtros():
    return {
        "universo": request.args.get("universo") or None,
        "grupo": request.args.get("grupo") or None,
        "dificultad": request.args.get("dificultad") or None,
        "estilo": request.args.getlist("estilo") or None,
        "tono": request.args.getlist("tono") or None,
        "q": request.args.get("q") or None,
    }


@facciones_bp.route("/")
def index():
    f = _leer_filtros()
    factions = get_factions(**f)
    return render_template("facciones/index.html", factions=factions,
                           stats=get_faction_stats(), opciones=get_faction_options(),
                           filtros_activos=f)


@facciones_bp.route("/api")
def api_index():
    f = _leer_filtros()
    results = get_factions(**f)
    payload = [{
        "slug": x["slug"], "nombre": x["nombre"], "lema": x.get("lema", ""),
        "universo": x.get("universo"), "grupo": x.get("grupo"),
        "dificultad": x.get("dificultad"), "estilo_juego": x.get("estilo_juego", ""),
        "tono": x.get("tono", []), "tags_quiz": x.get("tags_quiz", []),
        "color": x.get("color", {}),
    } for x in results]
    return jsonify({"results": payload, "total": len(payload),
                    "facets": compute_faction_facets(f)})


@facciones_bp.route("/<slug>")
def detail(slug):
    fac = resolve_faction(slug)
    if fac is None:
        abort(404)
    # Nombre de cada facción con ficha: lo que no esté aquí se muestra como texto, sin enlace.
    nombres = {f["slug"]: f["nombre"] for f in get_all_factions_raw()}
    # Libros del catálogo que citan esta facción: enlazan a su ficha con resumen sin spoilers.
    return render_template("facciones/detail.html", fac=fac, nombres=nombres, libros=get_books(faccion=slug))
