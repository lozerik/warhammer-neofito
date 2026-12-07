from flask import Blueprint, render_template, abort
from ..data_loader import get_universes, get_universe, get_other_games, get_factions
universos_bp = Blueprint("universos", __name__, url_prefix="/universos")
@universos_bp.route("/")
def index():
    return render_template("universos/index.html", universes=get_universes(), other_games=get_other_games())
@universos_bp.route("/<slug>")
def detail(slug):
    universe = get_universe(slug)
    if universe is None: abort(404)
    return render_template("universos/detail.html", universe=universe, factions=get_factions(universo=universe["id"]))
