import json
import re
from pathlib import Path

from app.models import ContactMessage

DATA = Path(__file__).resolve().parent.parent / "data"


def _load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def test_config_testing(app):
    assert app.config["TESTING"] is True
    assert app.config["SQLALCHEMY_DATABASE_URI"] == "sqlite:///:memory:"


def test_home(client):
    assert client.get("/").status_code == 200


def test_facciones(client):
    assert client.get("/facciones/").status_code == 200


def test_todas_las_fichas_responden(client):
    urls = [f"/facciones/{f['slug']}" for f in _load("factions.json")["facciones"]]
    urls += [f"/libros/{b['slug']}" for b in _load("books.json")["libros"]]
    urls += [f"/glosario/{t['slug']}" for t in _load("glossary.json")["terminos"]]
    urls += [f"/libros/rutas/{r['id']}" for r in _load("reading-routes.json")["rutas"]]
    fallos = [u for u in urls if client.get(u).status_code != 200]
    assert not fallos


def test_libros_no_enlazan_a_fichas_inexistentes(client):
    """Cualquier enlace /facciones/<slug> de una ficha de libro debe existir."""
    for b in _load("books.json")["libros"]:
        html = client.get(f"/libros/{b['slug']}").get_data(as_text=True)
        for slug in re.findall(r'href="/facciones/([^"/?#]+)"', html):
            assert client.get(f"/facciones/{slug}").status_code == 200, (b["slug"], slug)


# ---------------------------------------------------------------- quiz
def test_quiz_rechaza_respuestas_fuera_de_rango(client):
    quiz = _load("quiz.json")
    r = client.post("/quiz/", data={q["id"]: "99" for q in quiz["preguntas"]})
    assert "Responde todas las preguntas" in r.get_data(as_text=True)


def test_quiz_con_respuestas_validas_da_resultado(client):
    quiz = _load("quiz.json")
    r = client.post("/quiz/", data={q["id"]: "0" for q in quiz["preguntas"]})
    assert r.status_code == 200
    assert "Tu facción es" in r.get_data(as_text=True)


# ---------------------------------------------------------------- contacto
def _token(client):
    html = client.get("/contacto").get_data(as_text=True)
    return re.search(r'name="csrf_token" value="([^"]+)"', html).group(1)


def _mensajes(app):
    with app.app_context():
        return ContactMessage.query.count()


def test_contacto_guarda_mensaje_valido(app, client):
    data = {"csrf_token": _token(client), "nombre": "Ana", "email": "ana@example.com",
            "mensaje": "Hola"}
    r = client.post("/contacto", data=data)
    assert "Gracias" in r.get_data(as_text=True)
    assert _mensajes(app) == 1


def test_contacto_sin_token_csrf_no_guarda(app, client):
    client.get("/contacto")
    data = {"nombre": "Ana", "email": "ana@example.com", "mensaje": "Hola"}
    r = client.post("/contacto", data=data)
    assert "ha caducado" in r.get_data(as_text=True)
    assert _mensajes(app) == 0


def test_contacto_honeypot_no_guarda(app, client):
    data = {"csrf_token": _token(client), "nombre": "Bot", "email": "bot@example.com",
            "mensaje": "spam", "website": "http://spam"}
    client.post("/contacto", data=data)
    assert _mensajes(app) == 0


def test_contacto_email_invalido(app, client):
    data = {"csrf_token": _token(client), "nombre": "Ana", "email": "no-es-email",
            "mensaje": "Hola"}
    r = client.post("/contacto", data=data)
    assert "no parece válido" in r.get_data(as_text=True)
    assert _mensajes(app) == 0
