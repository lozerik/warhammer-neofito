"""Rutas de libros: listado, ficha, rutas de lectura y API de faceted search."""
from flask import Blueprint, abort, jsonify, render_template, request

from ..data_loader import (
    get_all_factions_raw,
    get_book,
    get_book_factions,
    get_book_sagas,
    get_books,
    get_books_by_slugs,
    get_reading_route,
    get_reading_routes,
)
from ..facets import compute_book_facets

libros_bp = Blueprint("libros", __name__, url_prefix="/libros")


def _leer_filtros():
    return {
        "universo": request.args.get("universo") or None,
        "faccion": request.args.get("faccion") or None,
        "saga": request.args.get("saga") or None,
        "nivel": request.args.get("nivel") or None,
        "q": request.args.get("q") or None,
    }


@libros_bp.route("/")
def index():
    f = _leer_filtros()
    books = get_books(**f)
    facs = get_book_factions()
    filter_meta = {
        "faccionLabels": {item["slug"]: item["nombre"] for item in facs},
    }
    return render_template("libros/index.html", books=books, sagas=get_book_sagas(),
                           book_factions=facs, rutas=get_reading_routes(),
                           facciones=get_all_factions_raw(), filtros_activos=f,
                           filter_meta=filter_meta)

@libros_bp.route("/api")
def api_index():
    f = _leer_filtros()
    results = get_books(**f)
    payload = [{
        "slug": b["slug"], "titulo": b["titulo"], "autor": b.get("autor", ""),
        "universo": b.get("universo"), "saga": b.get("saga", ""),
        "nivel": b.get("nivel", ""), "facciones": b.get("facciones", []),
    } for b in results]
    return jsonify({"results": payload, "total": len(payload),
                    "facets": compute_book_facets(f)})


@libros_bp.route("/<slug>")
def detail(slug):
    book = get_book(slug)
    if book is None:
        abort(404)
    # Solo se enlazan las facciones que tienen ficha; el resto sale como texto.
    facciones = {f["slug"]: f["nombre"] for f in get_all_factions_raw()}
    return render_template("libros/detail.html", book=book, facciones=facciones)


@libros_bp.route("/rutas/<rid>")
def route_detail(rid):
    route = get_reading_route(rid)
    if route is None:
        abort(404)
    return render_template("libros/ruta.html", route=route, books=get_books_by_slugs(route["libros"]))
