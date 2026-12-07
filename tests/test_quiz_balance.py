"""Balance del quiz: toda facción matriz debe poder ser resultado #1.
Si el greedy falla, usa la respuesta de q11 (atajo estético) para desempatrar.
Uso: pytest tests/test_quiz_balance.py -v
"""
import random
import pytest

from app import create_app
from app.data_loader import (_faction_tagset, get_all_factions_raw, get_quiz,
                             compute_quiz_result)


@pytest.fixture(scope="module")
def app():
    a = create_app("testing")
    a.config["TESTING"] = True
    return a


@pytest.fixture(scope="module")
def ctx(app):
    with app.app_context():
        yield


def _matrices():
    return [f for f in get_all_factions_raw() if not f.get("parent")]


def _tagsets():
    return {f["slug"]: _faction_tagset(f) for f in _matrices()}


def test_toda_faccion_es_alcanzable(ctx):
    quiz = get_quiz()
    ts = _tagsets()
    slugs = list(ts)
    inalcanzables = []

    # Identifica q11 (atajo) para usarlo como fallback.
    q_main = [q for q in quiz["preguntas"] if q["id"] != "q11"]
    q_atajo = next((q for q in quiz["preguntas"] if q["id"] == "q11"), None)

    for target in slugs:
        # Paso 1: greedy sobre q1-q10 maximizando ventaja sobre el mejor rival.
        answers = {}
        for q in q_main:
            best_i, best_delta = 0, -1e9
            for i, r in enumerate(q["respuestas"]):
                pesos = {k.lower(): v for k, v in r["pesos"].items()}
                gain_target = sum(v for k, v in pesos.items() if k in ts[target])
                max_rival = 0
                for s in slugs:
                    if s == target:
                        continue
                    g = sum(v for k, v in pesos.items() if k in ts[s])
                    if g > max_rival:
                        max_rival = g
                delta = gain_target - max_rival
                if delta > best_delta:
                    best_delta, best_i = delta, i
            answers[q["id"]] = best_i

        res = compute_quiz_result(answers)
        if res["ranking"] and res["ranking"][0]["slug"] == target:
            continue  # alcanzable sin atajo

        # Paso 2: añadir la respuesta de q11 que más favorezca a target.
        if q_atajo is None:
            inalcanzables.append(target)
            continue
        best_i, best_delta = 0, -1e9
        for i, r in enumerate(q_atajo["respuestas"]):
            pesos = {k.lower(): v for k, v in r["pesos"].items()}
            gain_target = sum(v for k, v in pesos.items() if k in ts[target])
            max_rival = max(
                (sum(v for k, v in pesos.items() if k in ts[s]) for s in slugs if s != target),
                default=0,
            )
            delta = gain_target - max_rival
            if delta > best_delta:
                best_delta, best_i = delta, i
        answers[q_atajo["id"]] = best_i
        res = compute_quiz_result(answers)
        if not res["ranking"] or res["ranking"][0]["slug"] != target:
            inalcanzables.append(target)

    assert not inalcanzables, f"Facciones inalcanzables como #1: {inalcanzables}"


def test_sin_empates_sistematicos(ctx):
    quiz = get_quiz()
    rng = random.Random(42)
    N = 60
    empates = 0
    for _ in range(N):
        answers = {q["id"]: rng.randrange(len(q["respuestas"])) for q in quiz["preguntas"]}
        res = compute_quiz_result(answers)
        if len(res["ranking"]) >= 2 and res["ranking"][0]["afinidad"] == res["ranking"][1]["afinidad"]:
            empates += 1
    assert empates < N, f"Empates sistemáticos: {empates}/{N}"