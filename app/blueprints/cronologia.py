"""Rutas de la cronología separada por universos."""
from flask import Blueprint, jsonify, render_template

from ..data_loader import get_all_factions_raw, get_glossary_map, get_timeline

cronologia_bp = Blueprint("cronologia", __name__, url_prefix="/cronologia")


@cronologia_bp.route("/")
def index():
    lineas = get_timeline()
    todas = get_all_factions_raw()
    facciones = {f["slug"]: f["nombre"] for f in todas}
    # Subfacción -> matriz: al filtrar por una matriz salen también los eventos de sus subfacciones.
    padres = {f["slug"]: f["parent"] for f in todas if f.get("parent")}
    terminos = {slug: t["termino"] for slug, t in get_glossary_map().items()}

    def con_matrices(slugs):
        return list(dict.fromkeys([*slugs, *(padres[s] for s in slugs if s in padres)]))

    return render_template("cronologia/index.html", lineas=lineas, facciones=facciones,
                           terminos=terminos, con_matrices=con_matrices)


@cronologia_bp.route("/api")
def api():
    return jsonify(get_timeline())
