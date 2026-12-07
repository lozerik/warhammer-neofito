"""App factory."""
import os
from flask import Flask, render_template
from flask import abort
from pathlib import Path

from .extensions import db
from .data_loader import preload_all


def create_app(config_name=None):
    _BASE = Path(__file__).resolve().parent.parent
    app = Flask(
        __name__,
        static_folder=str(_BASE / "static"),
        static_url_path="/static",
    )

    if config_name is None:
        config_name = os.environ.get("FLASK_ENV", "default")
    from config import configs
    app.config.from_object(configs.get(config_name, configs["default"]))

    db.init_app(app)

    # IMPORTANTE: preload_all debe estar DENTRO del contexto de la app
    with app.app_context():
        db.create_all()
        preload_all()

    from .blueprints.core import core_bp
    from .blueprints.universos import universos_bp
    from .blueprints.facciones import facciones_bp
    from .blueprints.libros import libros_bp
    from .blueprints.quiz import quiz_bp
    from .blueprints.cronologia import cronologia_bp
    from .blueprints.glosario import glosario_bp
    from .blueprints.empezar import empezar_bp
    from .blueprints.killteam import killteam_bp




    app.register_blueprint(core_bp)
    app.register_blueprint(universos_bp)
    app.register_blueprint(facciones_bp)
    app.register_blueprint(libros_bp)
    app.register_blueprint(quiz_bp)
    app.register_blueprint(cronologia_bp)
    app.register_blueprint(glosario_bp)
    app.register_blueprint(empezar_bp)
    app.register_blueprint(killteam_bp)

    @app.errorhandler(404)
    def not_found(err):
        return render_template("core/404.html"), 404

    @app.errorhandler(500)
    def server_error(err):
        return render_template("core/500.html"), 500

    @app.context_processor
    def inject_globals():
        from datetime import datetime
        from .data_loader import get_universes
        return {
            "anio": datetime.now().year,
            "universes_nav": get_universes(),
        }

    from .utils import t, slugify
    app.jinja_env.globals.update(t=t, slugify=slugify)

    return app