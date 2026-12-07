"""Añade la pregunta q11 al quiz.json para garantizar que toda facción matriz
es alcanzable como #1. Idempotente. Ejecución: python scripts/patch_quiz_q11.py
"""
import json
from pathlib import Path

Q = Path(__file__).resolve().parent.parent / "data" / "quiz.json"
quiz = json.loads(Q.read_text(encoding="utf-8-sig"))

Q11 = {
    "id": "q11",
    "texto": "Si tuvieras que elegir una imagen específica para tu ejército, ¿cuál te representa?",
    "respuestas": [
        {"texto": "Regimientos humanos defendiendo una ciudad fortificada",
         "pesos": {"unico-cities-of-sigmar": 5, "astra-militarum": 2, "orden": 1}},
        {"texto": "Lagartos ancestrales canalizando magia cósmica",
         "pesos": {"unico-seraphon": 5, "magia": 1}},
        {"texto": "Guerreros esbeltos de armaduras ornamentadas que convierten la guerra en arte",
         "pesos": {"unico-emperors-children": 5, "exceso": 1}},
        {"texto": "Acróbatas enmascarados que danzan entre disparos imposibles",
         "pesos": {"unico-harlequins": 5, "teatral": 1, "rapido": 1}},
        {"texto": "Drones tácticos y armaduras de crisis disparando en perfecta sincronía",
         "pesos": {"unico-tau-empire": 5, "drones": 1, "tecnologico": 1}},
        {"texto": "Legiones de metal eterno reparándose solas bajo una luz verdosa",
         "pesos": {"unico-necrones": 5, "metal": 1, "tecnologico": 1}},
        {"texto": "Héroes dorados que caen del cielo como estrellas",
         "pesos": {"unico-stormcast-eternals": 5, "celestial": 1, "orden": 1}},
        {"texto": "Hordas de orkos gritando WAAAGH! con chatarra brillante",
         "pesos": {"unico-orkos": 5, "waaagh": 1, "humor": 1}},
        {"texto": "Enjambre biológico devorando todo a su paso",
         "pesos": {"unico-tiranidos": 5, "biomasa": 1, "horror": 1}},
        {"texto": "Caballeros blindados de casas nobles pilotando máquinas colosales",
         "pesos": {"unico-imperial-knights": 5, "gigante": 1, "premium": 1}},
        {"texto": "Inquisidores y sus séquitos en misiones de espionaje galáctico",
         "pesos": {"unico-inquisicion": 5, "secreto": 1}},
        {"texto": "Hombres-rata paranoicos con máquinas enloquecidas",
         "pesos": {"unico-skaven": 5, "rata": 1, "humor": 1}},
    ]
}

if any(p["id"] == "q11" for p in quiz["preguntas"]):
    print("patch_quiz_q11: q11 ya existe, no se modifica.")
else:
    quiz["preguntas"].append(Q11)
    Q.write_text(json.dumps(quiz, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"patch_quiz_q11: añadida pregunta q11 con {len(Q11['respuestas'])} respuestas.")