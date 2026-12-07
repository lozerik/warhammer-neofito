import json
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def _fac_slugs():
    return {f["slug"] for f in load("factions.json")["facciones"]}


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
