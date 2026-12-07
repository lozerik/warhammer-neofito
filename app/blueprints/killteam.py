"""Rutas de la sección Kill Team."""
from flask import Blueprint, jsonify, render_template

from ..data_loader import _load

killteam_bp = Blueprint("killteam", __name__, url_prefix="/kill-team")


def _load_killteam():
    return _load("killteam.json")


@killteam_bp.route("/")
def index():
    data = _load_killteam()
    return render_template("killteam/index.html", kt=data)


@killteam_bp.route("/api/equipos")
def api_equipos():
    data = _load_killteam()
    return jsonify(data["comandos"])


@killteam_bp.route("/api/selector")
def api_selector():
    data = _load_killteam()
    return jsonify({"preguntas": data["selector"]["preguntas"], "equipos": data["comandos"]})
