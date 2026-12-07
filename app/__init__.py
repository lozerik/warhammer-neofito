"""App factory."""
import os
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, render_template
from werkzeug.middleware.proxy_fix import ProxyFix

from .data_loader import get_universes, preload_all
from .extensions import db
from .utils import slugify

_BASE = Path(__file__).resolve().parent.parent


def create_app(config_name=None):
    # Carga .env también al arrancar con `python run.py` (el comando `flask`
    # ya lo hacía solo). No pisa variables que ya estén definidas.
    load_dotenv(_BASE / ".env")

    app = Flask(
        __name__,
        static_folder=str(_BASE / "static"),
        static_url_path="/static",
    )

    if config_name is None:
        # APP_ENV es el nombre nuevo; FLASK_ENV se sigue aceptando por
        # compatibilidad con .env antiguos (Flask 3 ya no lo usa).
        config_name = os.environ.get("APP_ENV") or os.environ.get("FLASK_ENV") or "default"
    from config import configs
    app.config.from_object(configs.get(config_name, configs["default"]))

    if config_name == "production" and not os.environ.get("SECRET_KEY"):
        raise RuntimeError("En producción hay que definir SECRET_KEY en el entorno o en .env")

    if app.config["TRUST_PROXY"]:
        app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)

    (_BASE / "instance").mkdir(exist_ok=True)
    db.init_app(app)

    # Los modelos deben estar importados ANTES de create_all(); si no, SQLAlchemy
    # no los conoce y no crea ninguna tabla (la BD se quedaba vacía).
    from . import models  # noqa: F401

    # IMPORTANTE: preload_all debe estar DENTRO del contexto de la app
    with app.app_context():
        db.create_all()
        preload_all()

    from .blueprints.core import core_bp
    from .blueprints.cronologia import cronologia_bp
    from .blueprints.empezar import empezar_bp
    from .blueprints.facciones import facciones_bp
    from .blueprints.glosario import glosario_bp
    from .blueprints.killteam import killteam_bp
    from .blueprints.libros import libros_bp
    from .blueprints.quiz import quiz_bp
    from .blueprints.seo import seo_bp
    from .blueprints.universos import universos_bp

    for bp in (core_bp, universos_bp, facciones_bp, libros_bp, quiz_bp,
               cronologia_bp, glosario_bp, empezar_bp, killteam_bp, seo_bp):
        app.register_blueprint(bp)

    @app.errorhandler(404)
    def not_found(err):
        return render_template("core/404.html"), 404

    @app.errorhandler(500)
    def server_error(err):
        return render_template("core/500.html"), 500

    @app.context_processor
    def inject_globals():
        return {
            "anio": datetime.now().year,
            "universes_nav": get_universes(),
        }

    app.jinja_env.globals.update(slugify=slugify)

    from .cli import register_cli
    register_cli(app)

    return app
