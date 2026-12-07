from flask import Blueprint, render_template, request
from ..extensions import db
from ..models import ContactMessage
from ..data_loader import get_universes, get_other_games, get_faction_stats
core_bp = Blueprint("core", __name__)
@core_bp.route("/")
def home():
    return render_template("core/home.html", universes=get_universes(),
                           other_games=get_other_games(), stats=get_faction_stats())
@core_bp.route("/contacto", methods=["GET","POST"])
def contact():
    errors = {}; enviado = False
    if request.method == "POST":
        nombre = (request.form.get("nombre") or "").strip()
        email = (request.form.get("email") or "").strip()
        mensaje = (request.form.get("mensaje") or "").strip()
        if not nombre: errors["nombre"] = "Dinos tu nombre."
        if not email: errors["email"] = "Necesitamos un correo."
        if not mensaje: errors["mensaje"] = "Escribe tu mensaje."
        if not errors:
            db.session.add(ContactMessage(nombre=nombre, email=email, mensaje=mensaje))
            db.session.commit()
            enviado = True
    return render_template("core/contact.html", errors=errors, enviado=enviado)
