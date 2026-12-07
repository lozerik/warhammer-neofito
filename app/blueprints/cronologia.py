"""Rutas de la cronología separada por universos."""
from flask import Blueprint, render_template, jsonify, request

from ..data_loader import get_timeline, get_all_factions_raw

cronologia_bp = Blueprint("cronologia", __name__, url_prefix="/cronologia")


@cronologia_bp.route("/")
def index():
    lineas = get_timeline()
    facciones = {f["slug"]: f["nombre"] for f in get_all_factions_raw()}
    return render_template("cronologia/index.html", lineas=lineas, facciones=facciones)


@cronologia_bp.route("/api")
def api():
    return jsonify(get_timeline())