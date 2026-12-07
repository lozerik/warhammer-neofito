"""Cálculo de contadores por faceta para el faceted search.

Para cada categoría devuelve cuántos resultados habría si se aplicaran TODOS
los filtros activos EXCEPTO el de esa categoría (comportamiento estándar de
faceted search: permite ver cuántas opciones seguirían disponibles).
"""
from .data_loader import (
    _MAPA_GRUPO,
    _faction_tagset,
    _norm,
    get_books,
    get_faction_options,
    get_factions,
)

_ESTILOS = {"melee", "disparo", "aguante", "magia", "horda", "elite", "rapido", "tramas"}


def compute_faction_facets(f):
    """f: dict con universo, grupo, dificultad, estilo(list), tono(list), q."""
    out = {}
    opts = get_faction_options()
    for cat in ("universo", "grupo", "dificultad", "estilo", "tono"):
        f2 = dict(f)
        f2[cat] = None
        subset = get_factions(**f2)
        counts = {}
        for x in subset:
            if cat == "universo":
                v = x.get("universo")
                counts[v] = counts.get(v, 0) + 1
            elif cat == "grupo":
                g = _norm(x.get("grupo", ""))
                v = _MAPA_GRUPO.get(g, g)
                counts[v] = counts.get(v, 0) + 1
            elif cat == "dificultad":
                v = x.get("dificultad")
                counts[v] = counts.get(v, 0) + 1
            elif cat == "estilo":
                tagset = _faction_tagset(x)
                for e in opts["estilos"]:
                    if e in tagset:
                        counts[e] = counts.get(e, 0) + 1
            elif cat == "tono":
                for t in x.get("tono", []):
                    v = _norm(t)
                    counts[v] = counts.get(v, 0) + 1
        out[cat] = counts
    return out


def compute_book_facets(f):
    """f: dict con universo, faccion, saga, nivel, q."""
    out = {}
    for cat in ("universo", "faccion", "saga", "nivel"):
        f2 = dict(f)
        f2[cat] = None
        subset = get_books(**f2)
        counts = {}
        for b in subset:
            if cat == "faccion":
                for s in b.get("facciones", []):
                    counts[s] = counts.get(s, 0) + 1
            else:
                v = b.get(cat)
                if v:
                    counts[v] = counts.get(v, 0) + 1
        out[cat] = counts
    return out
