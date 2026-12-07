from datetime import UTC, datetime

from .extensions import db


class ContactMessage(db.Model):
    __tablename__ = "contact_messages"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(254), nullable=False)
    mensaje = db.Column(db.Text, nullable=False)
    creado_en = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(UTC))
    honeypot = db.Column(db.String(120), nullable=True)
    def __repr__(self):
        return f"<ContactMessage {self.email}>"


class ContactAttempt(db.Model):
    """Envíos recientes del formulario, para limitar cuántos acepta cada IP por hora.

    Por privacidad no se guarda la IP sino un HMAC de ella (con SECRET_KEY), y los
    registros de más de una hora se borran cada vez que se apunta uno nuevo.
    """
    __tablename__ = "contact_attempts"
    id = db.Column(db.Integer, primary_key=True)
    ip_hash = db.Column(db.String(64), nullable=False, index=True)
    creado_en = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(UTC))
