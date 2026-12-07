import hmac
import re
import secrets
from datetime import UTC, datetime, timedelta

from flask import Blueprint, current_app, render_template, request, session

from ..data_loader import get_faction_stats, get_other_games, get_universes
from ..extensions import db
from ..models import ContactAttempt, ContactMessage

core_bp = Blueprint("core", __name__)

# Comprobación sencilla: algo@algo.algo, sin espacios.
_EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def _csrf_token():
    """Token por sesión para que otra web no pueda enviar el formulario por ti."""
    if "csrf_token" not in session:
        session["csrf_token"] = secrets.token_urlsafe(32)
    return session["csrf_token"]


def _ip_hash():
    """Huella de la IP del visitante: permite contar sus envíos sin guardar la IP."""
    ip = request.remote_addr or "desconocida"
    clave = current_app.config["SECRET_KEY"].encode()
    return hmac.new(clave, ip.encode(), "sha256").hexdigest()


def _hace_una_hora():
    return datetime.now(UTC) - timedelta(hours=1)


def _envios_ultima_hora(ip_hash):
    return ContactAttempt.query.filter(ContactAttempt.ip_hash == ip_hash,
                                       ContactAttempt.creado_en >= _hace_una_hora()).count()


def _registrar_envio(ip_hash):
    # De paso se borran los registros caducados: la tabla nunca crece sin límite.
    ContactAttempt.query.filter(ContactAttempt.creado_en < _hace_una_hora()).delete()
    db.session.add(ContactAttempt(ip_hash=ip_hash))


@core_bp.route("/")
def home():
    return render_template("core/home.html", universes=get_universes(),
                           other_games=get_other_games(), stats=get_faction_stats())


@core_bp.route("/contacto", methods=["GET", "POST"])
def contact():
    errors = {}
    enviado = False
    status = 200
    if request.method == "POST":
        sent_token = request.form.get("csrf_token", "")
        if not secrets.compare_digest(sent_token, session.get("csrf_token", "")):
            errors["form"] = "El formulario ha caducado. Recarga la página e inténtalo de nuevo."
        elif (request.form.get("website") or "").strip():
            # Campo trampa relleno: es un bot. Fingimos éxito y no guardamos nada.
            enviado = True
        elif _envios_ultima_hora(_ip_hash()) >= current_app.config["CONTACT_MAX_PER_HOUR"]:
            errors["form"] = "Has enviado demasiados mensajes en la última hora. Inténtalo más tarde."
            status = 429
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
                _registrar_envio(_ip_hash())
                db.session.commit()
                enviado = True
    return render_template("core/contact.html", errors=errors, enviado=enviado,
                           csrf_token=_csrf_token()), status
