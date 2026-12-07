import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-cambia-esta-clave")
    DATA_DIR = BASE_DIR / "data"
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + str(BASE_DIR / "instance" / "neofito.sqlite3")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JSON_AS_ASCII = False
    # Mensajes de contacto que se aceptan por IP y hora.
    CONTACT_MAX_PER_HOUR = int(os.environ.get("CONTACT_MAX_PER_HOUR", "5"))
    # Ponlo a 1 si la web va detrás de un proxy inverso (nginx, Render...): así
    # la IP real sale de X-Forwarded-For y el límite no bloquea a todo el mundo.
    TRUST_PROXY = os.environ.get("TRUST_PROXY") == "1"


class DevelopmentConfig(Config):
    DEBUG = True


class TestingConfig(Config):
    TESTING = True
    DEBUG = False
    SECRET_KEY = "clave-de-tests"
    # Base de datos en memoria: los tests nunca tocan instance/neofito.sqlite3.
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"


class ProductionConfig(Config):
    DEBUG = False


configs = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
    "default": DevelopmentConfig,
}
