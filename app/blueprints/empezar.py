"""Ruta de la guía 'Cómo empezar': asistente ramificado con plan personalizado."""
from flask import Blueprint, render_template

from ..data_loader import _load, get_all_factions_raw

empezar_bp = Blueprint("empezar", __name__, url_prefix="/empezar")


@empezar_bp.route("/")
def index():
    data = _load("starter-guide.json")
    # Nombres de facción para el plan (en la web, el .txt y el PDF).
    nombres = {f["slug"]: f["nombre"] for f in get_all_factions_raw()}
    return render_template("empezar/index.html", sg=data, nombres=nombres)
