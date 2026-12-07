"""Ruta de la guía 'Cómo empezar': asistente ramificado con plan personalizado."""
from flask import Blueprint, render_template

from ..data_loader import _load

empezar_bp = Blueprint("empezar", __name__, url_prefix="/empezar")


@empezar_bp.route("/")
def index():
    data = _load("starter-guide.json")
    return render_template("empezar/index.html", sg=data)
