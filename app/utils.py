from unicodedata import normalize

_TRANSLATIONS = {
    "es": {"nav.inicio": "Inicio", "nav.universos": "Universos", "nav.facciones": "Facciones",
           "nav.libros": "Libros", "nav.quiz": "Quiz", "nav.empezar": "Empezar", "nav.glosario": "Glosario",
           "nav.contacto": "Contacto", "footer.disclaimer": "Proyecto fan no oficial. Warhammer es propiedad de Games Workshop Ltd."},
    "en": {}, "ca": {}
}
def t(key, lang="es"):
    return _TRANSLATIONS.get(lang, {}).get(key, key)
def slugify(text):
    text = normalize("NFKD", text or "").encode("ascii", "ignore").decode().lower().strip()
    text = "".join(c if c.isalnum() else "-" for c in text)
    return "-".join(part for part in text.split("-") if part)
