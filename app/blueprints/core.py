import re
import secrets

from flask import Blueprint, render_template, request, session

from ..data_loader import get_faction_stats, get_other_games, get_universes
from ..extensions import db
from ..models import ContactMessage

core_bp = Blueprint("core", __name__)

# Comprobación sencilla: algo@algo.algo, sin espacios.
_EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def _csrf_token():
    """Token por sesión para que otra web no pueda enviar el formulario por ti."""
    if "csrf_token" not in session:
        session["csrf_token"] = secrets.token_urlsafe(32)
    return session["csrf_token"]


@core_bp.route("/")
def home():
    return render_template("core/home.html", universes=get_universes(),
                           other_games=get_other_games(), stats=get_faction_stats())


@core_bp.route("/contacto", methods=["GET", "POST"])
def contact():
    errors = {}
    enviado = False
    if request.method == "POST":
        sent_token = request.form.get("csrf_token", "")
        if not secrets.compare_digest(sent_token, session.get("csrf_token", "")):
            errors["form"] = "El formulario ha caducado. Recarga la página e inténtalo de nuevo."
        elif (request.form.get("website") or "").strip():
            # Campo trampa relleno: es un bot. Fingimos éxito y no guardamos nada.
            enviado = True
        else:
            nombre = (request.form.get("nombre") or "").strip()
            email = (request.form.get("email") or "").strip()
            mensaje = (request.form.get("mensaje") or "").strip()
            if not nombre:
                errors["nombre"] = "Dinos tu nombre."
            if not email:
                errors["email"] = "Necesitamos un correo."
            elif not _EMAIL_RE.match(email):
                errors["email"] = "Ese correo no parece válido."
            if not mensaje:
                errors["mensaje"] = "Escribe tu mensaje."
            if not errors:
                db.session.add(ContactMessage(nombre=nombre[:120], email=email[:254],
                                              mensaje=mensaje))
                db.session.commit()
                enviado = True
    return render_template("core/contact.html", errors=errors, enviado=enviado,
                           csrf_token=_csrf_token())
