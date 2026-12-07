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
