"""Capa de acceso a datos: carga JSON con caché, resuelve subfacciones,
filtra facciones/libros y calcula el resultado del quiz (top-3 con %)."""
import json
import unicodedata
from functools import cache
from pathlib import Path

from flask import current_app


# ---------------------------------------------------------------- carga base
@cache
def _load_json(abs_path):
    with open(abs_path, encoding="utf-8") as fh:
        return json.load(fh)


def _load(name):
    path = Path(current_app.config["DATA_DIR"]) / name
    return _load_json(str(path))


def preload_all():
    for name in ("universes.json", "other-games.json", "quiz.json", "glossary.json",
                 "timeline.json", "factions.json", "books.json", "reading-routes.json"):
        _load(name)


def _norm(text):
    """Minúsculas y sin tildes: búsqueda insensible a mayúsculas/acentos."""
    return unicodedata.normalize("NFKD", text or "").encode("ascii", "ignore").decode().lower()


# ---------------------------------------------------------------- universos
# Valores de "universo" de los libros que cuentan para cada universo: la Herejía
# de Horus es el pasado de 40K y Warhammer Fantasy (el Mundo que Fue) el de AoS.
_LIBROS_POR_UNIVERSO = {"40k": {"40k", "heresy"}, "aos": {"aos", "fantasy"}}


def get_universes():
    """Universos con sus estadísticas calculadas al vuelo a partir de los JSON,
    para que nunca se queden desfasadas al añadir facciones o libros."""
    matrices = [f for f in get_all_factions_raw() if not f.get("parent")]
    libros = _load("books.json")["libros"]
    out = []
    for u in _load("universes.json")["universes"]:
        tipos = _LIBROS_POR_UNIVERSO.get(u["id"], {u["id"]})
        estadisticas = {
            "facciones": sum(1 for f in matrices if f.get("universo") == u["id"]),
            "libros": sum(1 for b in libros if b.get("universo") in tipos),
        }
        # Copia: no se modifica el dict en caché de _load_json.
        out.append({**u, "estadisticas": estadisticas})
    return out


def get_universe(uid):
    for u in get_universes():
        if u["id"] == uid or u["slug"] == uid:
            return u
    return None


def get_other_games():
    return _load("other-games.json")["juegos"]


# ---------------------------------------------------------------- facciones
_MAPA_GRUPO = {"imperium": "orden", "orden": "orden", "caos": "caos",
               "xenos": "xenos", "muerte": "muerte", "destruccion": "destruccion"}


def get_all_factions_raw():
    return _load("factions.json")["facciones"]


def _faction_by_slug(slug):
    for f in get_all_factions_raw():
        if f["slug"] == slug:
            return f
    return None


def resolve_faction(slug):
    fac = _faction_by_slug(slug)
    if fac is None:
        return None
    result = dict(fac)
    result["es_subfaccion"] = bool(fac.get("parent"))
    if fac.get("parent"):
        parent = _faction_by_slug(fac["parent"])
        if parent is None:
            return None
        for key in ("universo", "grupo", "estilo_juego", "dificultad", "tono",
                    "tags_quiz", "empezar", "color"):
            result.setdefault(key, parent.get(key))
        result["matriz"] = {"slug": parent["slug"], "nombre": parent["nombre"]}
        result.setdefault("lore", parent.get("lore", ""))
    else:
        result["matriz"] = None
    return result


def _faction_tagset(fac):
    """Conjunto de etiquetas normalizadas contra las que puntúa el quiz/filtros."""
    grupo = _norm(fac.get("grupo", ""))
    tags = {_MAPA_GRUPO.get(grupo, grupo), grupo, _norm(fac.get("universo")),
            _norm(fac.get("dificultad"))}
    tags |= {_norm(t) for t in fac.get("tono", [])}
    tags |= {_norm(t) for t in fac.get("tags_quiz", [])}
    tags.discard("")
    return tags


def get_factions(universo=None, grupo=None, dificultad=None,
                 estilo=None, tono=None, q=None):
    """Filtros combinables: AND entre categorías, OR dentro de una categoría
    (estilo/tono aceptan listas). Búsqueda de texto insensible a tildes."""
    out = []
    estilo_l = [_norm(e) for e in (estilo or [])] if isinstance(estilo, (list, tuple)) else ([_norm(estilo)] if estilo else [])
    tono_l = [_norm(t) for t in (tono or [])] if isinstance(tono, (list, tuple)) else ([_norm(tono)] if tono else [])
    for f in get_all_factions_raw():
        if f.get("parent"):
            continue
        if universo and f.get("universo") != universo:
            continue
        if grupo and _MAPA_GRUPO.get(_norm(f.get("grupo", "")), _norm(f.get("grupo", ""))) != _norm(grupo):
            continue
        if dificultad and f.get("dificultad") != dificultad:
            continue
        tagset = _faction_tagset(f)
        if estilo_l and not (set(estilo_l) & tagset):
            continue
        if tono_l and not (set(tono_l) & tagset):
            continue
        if q:
            haystack = _norm(f"{f.get('nombre','')} {f.get('lema','')} {f.get('lore','')} "
                             f"{f.get('estilo_juego','')} {' '.join(f.get('tono', []))}")
            if _norm(q) not in haystack:
                continue
        out.append(f)
    return out


def get_faction_options():
    """Opciones únicas para poblar los selects del filtro."""
    tonos, estilos = set(), set()
    for f in get_all_factions_raw():
        if f.get("parent"):
            continue
        tonos |= {_norm(t) for t in f.get("tono", [])}
        estilos |= {_norm(t) for t in f.get("tags_quiz", [])}
    return {
        "universos": ["40k", "aos"],
        "grupos": sorted({"orden", "caos", "xenos", "muerte", "destruccion"}),
        "dificultades": ["principiante", "medio", "avanzado"],
        "estilos": sorted(e for e in estilos if e in
                          {"melee", "disparo", "aguante", "magia", "horda", "elite", "rapido", "tramas"}),
        "tonos": sorted(t for t in tonos),
    }


def get_faction_stats():
    facs = get_all_factions_raw()
    matrices = [f for f in facs if not f.get("parent")]
    return {"total": len(facs), "matrices": len(matrices),
            "cuarenta_k": sum(1 for f in matrices if f.get("universo") == "40k"),
            "aos": sum(1 for f in matrices if f.get("universo") == "aos")}


# ---------------------------------------------------------------- libros
def get_books(universo=None, faccion=None, saga=None, nivel=None, q=None):
    out = []
    for b in _load("books.json")["libros"]:
        if universo and b.get("universo") != universo:
            continue
        if faccion and faccion not in b.get("facciones", []):
            continue
        if saga and b.get("saga") != saga:
            continue
        if nivel and b.get("nivel") != nivel:
            continue
        if q:
            haystack = _norm(f"{b.get('titulo','')} {b.get('autor','')} {b.get('sinopsis','')} {b.get('saga','')}")
            if _norm(q) not in haystack:
                continue
        out.append(b)
    return out


def get_book(slug):
    for b in _load("books.json")["libros"]:
        if b["slug"] == slug:
            return b
    return None


def get_book_sagas():
    return sorted({b.get("saga", "") for b in _load("books.json")["libros"] if b.get("saga")})


def get_book_factions():
    """Slugs de facción que aparecen en algún libro (para el selector)."""
    slugs = set()
    for b in _load("books.json")["libros"]:
        slugs |= set(b.get("facciones", []))
    known = {f["slug"]: f["nombre"] for f in get_all_factions_raw()}
    return [{"slug": s, "nombre": known.get(s, s)} for s in sorted(slugs)]


def get_reading_routes():
    return _load("reading-routes.json")["rutas"]


def get_reading_route(rid):
    for r in get_reading_routes():
        if r["id"] == rid:
            return r
    return None


def get_books_by_slugs(slugs):
    index = {b["slug"]: b for b in _load("books.json")["libros"]}
    return [index[s] for s in slugs if s in index]


# ---------------------------------------------------------------- cronología / glosario
def get_timeline():
    return _load("timeline.json")["lineas"]


def get_glossary():
    return _load("glossary.json")["terminos"]


def get_glossary_map():
    return {t["slug"]: t for t in get_glossary()}


# ---------------------------------------------------------------- quiz
def get_quiz():
    return _load("quiz.json")


def compute_quiz_result(answers):
    """answers: {question_id: indice_respuesta}. Devuelve top-3 con % de afinidad.

    Puntúa cada respuesta contra el set de tags normalizados de cada facción
    (grupo mapeado + universo + dificultad + tono + tags_quiz). Una respuesta
    puede sumar a varias facciones a la vez (pesos, no mapeo 1-a-1).
    """
    quiz = get_quiz()
    total_emitido = 0
    scores = {}
    for q in quiz["preguntas"]:
        idx = answers.get(q["id"])
        if idx is None or not (0 <= idx < len(q["respuestas"])):
            continue
        pesos = {_norm(k): v for k, v in q["respuestas"][idx]["pesos"].items()}
        total_emitido += sum(pesos.values())
        for fac in get_all_factions_raw():
            if fac.get("parent"):
                continue
            tagset = _faction_tagset(fac)
            gain = sum(w for tag, w in pesos.items() if tag in tagset)
            if gain:
                scores[fac["slug"]] = scores.get(fac["slug"], 0) + gain

    ranking = sorted(scores.items(), key=lambda kv: -kv[1])
    resultado = []
    for slug, score in ranking[:3]:
        fac = _faction_by_slug(slug)
        pct = round(100 * score / total_emitido) if total_emitido else 0
        resultado.append({"slug": slug, "nombre": fac["nombre"], "lema": fac.get("lema", ""),
                          "universo": fac.get("universo"), "dificultad": fac.get("dificultad"),
                          "color": fac.get("color", {}), "afinidad": pct})
    return {"ranking": resultado,
            "primary": resultado[0] if resultado else None,
            "secondary": resultado[1] if len(resultado) > 1 else None,
            "tertiary": resultado[2] if len(resultado) > 2 else None}
