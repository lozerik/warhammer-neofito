import json
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def _fac_slugs():
    return {f["slug"] for f in load("factions.json")["facciones"]}


def _facciones():
    return load("factions.json")["facciones"]


# ---------------------------------------------------------------- integridad básica
# (sustituye al antiguo script check_data.py)
def test_todos_los_json_se_cargan():
    for path in sorted(DATA.glob("*.json")):
        assert isinstance(load(path.name), dict), path.name


def test_hay_libros_y_rutas_de_lectura():
    assert load("books.json")["libros"]
    assert load("reading-routes.json")["rutas"]


def test_hay_facciones_matrices_de_ambos_universos():
    matrices = [f for f in _facciones() if not f.get("parent")]
    assert any(f.get("universo") == "40k" for f in matrices)
    assert any(f.get("universo") == "aos" for f in matrices)


def test_campos_obligatorios_de_facciones():
    """Las matrices necesitan sus datos de juego; las subfacciones los heredan."""
    faltan = []
    for f in _facciones():
        campos = ("slug", "nombre", "lore") if f.get("parent") else (
            "slug", "nombre", "universo", "grupo", "lore", "dificultad", "color")
        faltan += [(f.get("slug"), c) for c in campos if not f.get(c)]
    assert not faltan


def test_universes():
    ids = [u["id"] for u in load("universes.json")["universes"]]
    assert {"40k", "aos"} <= set(ids)


def test_slugs_unicos():
    for name, key in (("factions.json", "facciones"), ("books.json", "libros"),
                      ("glossary.json", "terminos")):
        slugs = [x["slug"] for x in load(name)[key]]
        assert len(slugs) == len(set(slugs)), name


def test_subfacciones_tienen_matriz():
    slugs = _fac_slugs()
    huerfanas = [f["slug"] for f in load("factions.json")["facciones"]
                 if f.get("parent") and f["parent"] not in slugs]
    assert not huerfanas


def test_rutas_de_lectura_apuntan_a_libros_existentes():
    libros = {b["slug"] for b in load("books.json")["libros"]}
    rotos = [(r["id"], s) for r in load("reading-routes.json")["rutas"]
             for s in r["libros"] if s not in libros]
    assert not rotos


# ---------------------------------------------------------------- referencias cruzadas
def _eventos():
    for linea in load("timeline.json")["lineas"]:
        for era in linea["eras"]:
            for ev in era["eventos"]:
                yield linea["id"], ev


def test_libros_citan_facciones_existentes():
    slugs = _fac_slugs()
    rotos = [(b["slug"], s) for b in load("books.json")["libros"]
             for s in b.get("facciones", []) if s not in slugs]
    assert not rotos, f"Libros que citan facciones sin ficha: {rotos}"


def test_cronologia_cita_facciones_existentes():
    slugs = _fac_slugs()
    rotos = [(linea, ev["id"], s) for linea, ev in _eventos()
             for s in ev.get("facciones", []) if s not in slugs]
    assert not rotos, f"Eventos que citan facciones sin ficha: {rotos}"


def test_cronologia_cita_terminos_del_glosario():
    glosario = {t["slug"] for t in load("glossary.json")["terminos"]}
    rotos = [(linea, ev["id"], s) for linea, ev in _eventos()
             for s in ev.get("terminos", []) if s not in glosario]
    assert not rotos, f"Eventos que citan términos inexistentes: {rotos}"


# ---------------------------------------------------------------- lore y fuentes
_LEXICANUM = ("https://wh40k.lexicanum.com/wiki/", "https://ageofsigmar.lexicanum.com/wiki/")


def _problemas_de_lore(item, max_resumen=None):
    """Lista de problemas del lore de una facción o universo (vacía si está bien)."""
    problemas = []
    historia = item.get("historia", [])
    if not 2 <= len(historia) <= 3 or not all(isinstance(p, str) and len(p) > 80 for p in historia):
        problemas.append("historia: hacen falta 2-3 párrafos de texto")
    if max_resumen and len(item.get("lore", "")) > max_resumen:
        problemas.append(f"lore: el resumen pasa de {max_resumen} caracteres")
    fuentes = item.get("fuentes", [])
    if not all(f.get("titulo") and f.get("url", "").startswith("https://") for f in fuentes):
        problemas.append("fuentes: cada una necesita título y URL https")
    if not any(f.get("url", "").startswith(_LEXICANUM) for f in fuentes):
        problemas.append("fuentes: falta el artículo de Lexicanum")
    return problemas


def test_todas_las_facciones_tienen_historia_y_fuentes():
    """El resumen (lore) sale en tarjetas y en la meta descripción: debe ser breve."""
    malas = {f["slug"]: p for f in _facciones() if (p := _problemas_de_lore(f, max_resumen=240))}
    assert not malas, malas


def test_fuentes_de_cada_faccion_son_de_su_universo():
    universo = {f["slug"]: f.get("universo") for f in _facciones() if not f.get("parent")}
    dominio = {"40k": "wh40k.lexicanum.com", "aos": "ageofsigmar.lexicanum.com"}
    malas = []
    for f in _facciones():
        esperado = dominio[universo[f.get("parent") or f["slug"]]]
        if not any(esperado in x["url"] for x in f.get("fuentes", [])):
            malas.append(f["slug"])
    assert not malas


def test_universos_tienen_historia_y_fuentes():
    malos = {u["id"]: p for u in load("universes.json")["universes"] if (p := _problemas_de_lore(u))}
    assert not malos, malos


# ---------------------------------------------------------------- libros
def _libros():
    return load("books.json")["libros"]


def test_todos_los_libros_tienen_resumen_sin_spoilers():
    """Sinopsis de una o dos frases (tarjetas y meta descripción) y resumen de 2-3 párrafos."""
    malos = []
    for b in _libros():
        resumen = b.get("resumen", [])
        if not 2 <= len(resumen) <= 3 or not all(isinstance(p, str) and p.strip() for p in resumen):
            malos.append((b["slug"], "resumen: hacen falta 2-3 párrafos"))
        elif sum(len(p) for p in resumen) < 250:
            malos.append((b["slug"], "resumen: demasiado corto"))
        if not 0 < len(b.get("sinopsis", "")) <= 200:
            malos.append((b["slug"], "sinopsis: vacía o de más de 200 caracteres"))
    assert not malos, malos


def test_no_quedan_libros_inventados():
    """Estos títulos no existen; se sustituyeron por Dominion, Gods and Mortals, Bloodlines y
    Legends of the Space Marines."""
    inventados = {"mortal-gods", "realmsgate-anthology", "warhammer-crime-the-iron-star",
                  "space-marine-battles-anthology"}
    assert not inventados & {b["slug"] for b in _libros()}


def test_autores_corregidos():
    autores = {b["slug"]: b["autor"] for b in _libros()}
    esperados = {"false-gods": "Graham McNeill", "betrayer": "Aaron Dembski-Bowden",
                 "warboss": "Mike Brooks", "farsight-crisis-of-faith": "Phil Kelly",
                 "path-of-the-dark-eldar": "Andy Chambers", "realmslayer": "David Guymer"}
    assert {s: autores.get(s) for s in esperados} == esperados


def test_numeros_de_saga_coherentes():
    """Sin números repetidos dentro de una saga, y sin número en novelas sueltas ni antologías."""
    vistos, malos = set(), []
    for b in _libros():
        n = b.get("orden_en_saga")
        if b["saga"] in ("Novelas independientes", "Antologías"):
            if n is not None:
                malos.append((b["slug"], "no debería llevar número"))
        elif n is not None:
            if (b["saga"], n) in vistos:
                malos.append((b["slug"], f"número {n} repetido en {b['saga']}"))
            vistos.add((b["saga"], n))
    assert not malos, malos
