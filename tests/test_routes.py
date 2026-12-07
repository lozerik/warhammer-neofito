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


def _enlaces_rotos(client, urls):
    """Enlaces /facciones/<slug> o /glosario/<slug> de esas páginas que no responden 200."""
    rotos = []
    for url in urls:
        html = client.get(url).get_data(as_text=True)
        for destino in set(re.findall(r'href="(/(?:facciones|glosario)/[^"/?#]+)"', html)):
            if client.get(destino).status_code != 200:
                rotos.append((url, destino))
    return rotos


def test_libros_no_enlazan_a_fichas_inexistentes(client):
    urls = [f"/libros/{b['slug']}" for b in _load("books.json")["libros"]]
    assert not _enlaces_rotos(client, urls)


def test_facciones_no_enlazan_a_fichas_inexistentes(client):
    """Relacionadas y subfacciones sin ficha deben salir como texto, no como enlace."""
    urls = [f"/facciones/{f['slug']}" for f in _load("factions.json")["facciones"]]
    assert not _enlaces_rotos(client, urls)


def test_cronologia_enlaza_facciones_y_terminos(client):
    html = client.get("/cronologia/").get_data(as_text=True)
    assert 'href="/facciones/word-bearers"' in html
    assert 'href="/glosario/emperador"' in html
    assert not _enlaces_rotos(client, ["/cronologia/"])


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


# ---------------------------------------------------------------- universos
def test_estadisticas_de_universos_se_calculan(app):
    from app.data_loader import get_universes

    with app.app_context():
        stats = {u["id"]: u["estadisticas"] for u in get_universes()}
    matrices = [f for f in _load("factions.json")["facciones"] if not f.get("parent")]
    assert stats["40k"]["facciones"] == sum(1 for f in matrices if f["universo"] == "40k")
    assert stats["aos"]["facciones"] == sum(1 for f in matrices if f["universo"] == "aos")
    assert stats["40k"]["libros"] > 0 and stats["aos"]["libros"] > 0


def test_pagina_de_universo_muestra_cifras_y_alias(client):
    html = client.get("/universos/warhammer-40000").get_data(as_text=True)
    assert "Facciones de Warhammer 40K" in html
    assert "facciones jugables" in html
