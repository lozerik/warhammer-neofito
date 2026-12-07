import json
import re
from pathlib import Path

from app.extensions import db
from app.models import ContactAttempt, ContactMessage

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



def _enviar(client, nombre="Ana"):
    data = {"csrf_token": _token(client), "nombre": nombre, "email": "ana@example.com",
            "mensaje": f"Hola, soy {nombre}"}
    return client.post("/contacto", data=data)


def test_contacto_limita_envios_por_ip_y_hora(app, client):
    app.config["CONTACT_MAX_PER_HOUR"] = 2
    assert _enviar(client, "Uno").status_code == 200
    assert _enviar(client, "Dos").status_code == 200
    r = _enviar(client, "Tres")
    assert r.status_code == 429
    assert "demasiados mensajes" in r.get_data(as_text=True)
    assert _mensajes(app) == 2


def test_contacto_limite_es_por_ip(app, client):
    app.config["CONTACT_MAX_PER_HOUR"] = 1
    assert _enviar(client).status_code == 200
    data = {"csrf_token": _token(client), "nombre": "Otra", "email": "otra@example.com", "mensaje": "Hola"}
    r = client.post("/contacto", data=data, environ_base={"REMOTE_ADDR": "10.0.0.2"})
    assert r.status_code == 200
    assert _mensajes(app) == 2


def test_contacto_no_guarda_la_ip_en_claro(app, client):
    _enviar(client)
    with app.app_context():
        intento = ContactAttempt.query.one()
    assert "127.0.0.1" not in intento.ip_hash
    assert len(intento.ip_hash) == 64


# ---------------------------------------------------------------- comando flask mensajes
def test_comando_mensajes_sin_mensajes(app):
    result = app.test_cli_runner().invoke(args=["mensajes"])
    assert result.exit_code == 0
    assert "No hay mensajes guardados." in result.output


def test_comando_mensajes_lista_del_mas_reciente_al_mas_antiguo(app):
    with app.app_context():
        for nombre in ("Primero", "Segundo"):
            db.session.add(ContactMessage(nombre=nombre, email="x@example.com", mensaje="Línea 1\nLínea 2"))
            db.session.commit()
    runner = app.test_cli_runner()
    salida = runner.invoke(args=["mensajes"]).output
    assert salida.index("Segundo") < salida.index("Primero")
    assert "    Línea 2" in salida
    assert "Mostrando 2 de 2 mensajes." in salida

    salida = runner.invoke(args=["mensajes", "--ultimos", "1"]).output
    assert "Segundo" in salida and "Primero" not in salida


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


def test_pagina_de_universo_muestra_historia_y_fuentes(client):
    html = client.get("/universos/age-of-sigmar").get_data(as_text=True)
    assert "La historia en pocas palabras" in html
    assert "Para saber más" in html
    assert 'href="https://ageofsigmar.lexicanum.com/wiki/Mortal_Realms"' in html


# ---------------------------------------------------------------- lore de facciones
def test_ficha_muestra_historia_completa_y_fuentes(client):
    fac = next(f for f in _load("factions.json")["facciones"] if f["slug"] == "death-guard")
    html = client.get("/facciones/death-guard").get_data(as_text=True)
    for parrafo in fac["historia"]:
        assert parrafo.split(",")[0] in html
    assert "Para saber más" in html
    assert 'href="https://wh40k.lexicanum.com/wiki/Death_Guard"' in html


def test_ficha_de_faccion_enlaza_sus_libros(client):
    html = client.get("/facciones/death-guard").get_data(as_text=True)
    assert "Con resumen en esta guía" in html
    assert 'href="/libros/lords-of-silence"' in html


# ---------------------------------------------------------------- libros
def test_ficha_de_libro_muestra_resumen_sin_spoilers(client):
    libro = next(b for b in _load("books.json")["libros"] if b["slug"] == "dominion")
    html = client.get("/libros/dominion").get_data(as_text=True)
    assert "De qué va (sin spoilers)" in html
    for parrafo in libro["resumen"]:
        assert parrafo.split(",")[0] in html


def test_libro_sin_facciones_no_muestra_la_seccion(client):
    html = client.get("/libros/bloodlines").get_data(as_text=True)
    assert "Facciones vinculadas" not in html


def test_enlaces_externos_del_lore_no_filtran_el_referer(client):
    """Todo enlace externo de las fichas abre en otra pestaña con noopener noreferrer."""
    malos = []
    for f in _load("factions.json")["facciones"]:
        html = client.get(f"/facciones/{f['slug']}").get_data(as_text=True)
        for etiqueta in re.findall(r'<a [^>]*href="https://[^"]+"[^>]*>', html):
            if 'rel="noopener noreferrer"' not in etiqueta or 'target="_blank"' not in etiqueta:
                malos.append((f["slug"], etiqueta))
    assert not malos


def test_create_app_crea_las_tablas_en_un_proceso_limpio():
    """En un intérprete nuevo (sin importar app.models antes) deben existir las tablas.
    Los demás tests no lo detectan porque importan los modelos antes de crear la app."""
    import subprocess
    import sys

    codigo = ("from app import create_app; from app.extensions import db; a = create_app('testing'); "
              "ctx = a.app_context(); ctx.push(); print(sorted(db.inspect(db.engine).get_table_names()))")
    raiz = Path(__file__).resolve().parent.parent
    salida = subprocess.run([sys.executable, "-c", codigo], cwd=raiz, capture_output=True, text=True, check=True)
    assert "contact_messages" in salida.stdout and "contact_attempts" in salida.stdout


# ---------------------------------------------------------------- privacidad
def test_no_se_cargan_fuentes_de_google(client):
    html = client.get("/").get_data(as_text=True)
    assert "googleapis" not in html and "gstatic" not in html
    assert "css/fonts.css" in html


def test_fuentes_locales_se_sirven(client):
    css = client.get("/static/css/fonts.css").get_data(as_text=True)
    for archivo in set(re.findall(r"url\('\.\./fonts/([^']+)'\)", css)):
        r = client.get(f"/static/fonts/{archivo}")
        assert r.status_code == 200 and r.data[:4] == b"wOF2", archivo
        r.close()


# ---------------------------------------------------------------- PDF del plan "Cómo empezar"
def test_empezar_carga_el_pdf_tematico(client):
    html = client.get("/empezar/").get_data(as_text=True)
    assert "js/plan-pdf.js" in html
    assert 'data-fuentes-pdf="/static/fonts/pdf/"' in html
    assert 'data-jspdf="/static/js/vendor/jspdf.umd.min.js"' in html
    assert "cdnjs" not in html
    nombres = json.loads(re.search(r'id="sgNombres">(.*?)</script>', html, re.S).group(1))
    assert nombres["inquisicion"] and nombres["stormcast-eternals"]


def test_fuentes_del_pdf_se_sirven_como_ttf(client):
    """plan-pdf.js incrusta estas TTF (jsPDF no admite woff2)."""
    js = client.get("/static/js/plan-pdf.js").get_data(as_text=True)
    archivos = set(re.findall(r"'([\w-]+\.ttf)'", js))
    assert {"cinzel-bold.ttf", "inter-regular.ttf", "inter-bold.ttf"} <= archivos
    for archivo in archivos:
        r = client.get(f"/static/fonts/pdf/{archivo}")
        assert r.status_code == 200 and r.data[:4] == b"\x00\x01\x00\x00", archivo
        r.close()


def test_jspdf_se_sirve_desde_la_propia_web(client):
    r = client.get("/static/js/vendor/jspdf.umd.min.js")
    assert r.status_code == 200 and b"Version 2.5.1" in r.data[:300]
    assert b"sourceMappingURL" not in r.data  # el .map no se incluye: evita un 404 en las devtools
    r.close()
    licencia = client.get("/static/js/vendor/jspdf-LICENSE.txt")
    assert b"Permission is hereby granted" in licencia.data
    licencia.close()


def test_ninguna_pagina_carga_scripts_ni_estilos_de_terceros(client):
    """Privacidad: scripts, hojas de estilo y precargas salen de la propia web
    (los iframes de vídeo, que el usuario activa a mano, no cuentan)."""
    externos = []
    for url in _urls_sitemap(client):
        html = client.get(url.replace("http://localhost", "")).get_data(as_text=True)
        for etiqueta in re.findall(r"<(?:script|link)\b[^>]*>", html):
            carga = "src=" in etiqueta or re.search(r'rel="(?:stylesheet|preload|modulepreload)"', etiqueta)
            if carga and re.search(r'(?:src|href)="(?:https?:)?//', etiqueta):
                externos.append((url, etiqueta))
    assert not externos


# ---------------------------------------------------------------- SEO
def _urls_sitemap(client):
    import xml.etree.ElementTree as ET

    r = client.get("/sitemap.xml")
    assert r.status_code == 200 and r.mimetype == "application/xml"
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    return [loc.text for loc in ET.fromstring(r.data).findall("s:url/s:loc", ns)]


def test_sitemap_incluye_todas_las_fichas(client):
    rutas = {u.replace("http://localhost", "") for u in _urls_sitemap(client)}
    esperadas = {f"/facciones/{f['slug']}" for f in _load("factions.json")["facciones"]}
    esperadas |= {f"/libros/{b['slug']}" for b in _load("books.json")["libros"]}
    esperadas |= {f"/glosario/{t['slug']}" for t in _load("glossary.json")["terminos"]}
    assert not esperadas - rutas


def test_todas_las_urls_del_sitemap_responden(client):
    urls = _urls_sitemap(client)
    assert len(urls) == len(set(urls)), "URLs duplicadas en el sitemap"
    fallos = [u for u in urls if client.get(u.replace("http://localhost", "")).status_code != 200]
    assert not fallos


def test_robots_apunta_al_sitemap_y_excluye_las_api(client):
    r = client.get("/robots.txt")
    texto = r.get_data(as_text=True)
    assert r.mimetype == "text/plain"
    assert "Sitemap: http://localhost/sitemap.xml" in texto
    assert "Disallow: /facciones/api" in texto
