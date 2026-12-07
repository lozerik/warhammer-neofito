from datetime import datetime, timezone
from .extensions import db
class ContactMessage(db.Model):
    __tablename__ = "contact_messages"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(254), nullable=False)
    mensaje = db.Column(db.Text, nullable=False)
    creado_en = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))
    honeypot = db.Column(db.String(120), nullable=True)
    def __repr__(self):
        return f"<ContactMessage {self.email}>"
