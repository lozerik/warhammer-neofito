from unicodedata import normalize


def slugify(text):
    text = normalize("NFKD", text or "").encode("ascii", "ignore").decode().lower().strip()
    text = "".join(c if c.isalnum() else "-" for c in text)
    return "-".join(part for part in text.split("-") if part)
