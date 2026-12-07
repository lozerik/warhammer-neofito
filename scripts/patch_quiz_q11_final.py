"""Reemplaza la pregunta q11 del quiz por una versión ampliada (15 respuestas)
que cubre tambien daughters-of-khaine, idoneth-deepkin y nighthaunt, y sube el
peso del tag unico-* a 6 para garantizar separacion. Idempotente (sobrescribe q11).
Ejecución: python scripts/patch_quiz_q11_final.py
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
         "pesos": {"unico-cities-of-sigmar": 6, "astra-militarum": 2, "orden": 1}},
        {"texto": "Lagartos ancestrales canalizando magia cósmica",
         "pesos": {"unico-seraphon": 6, "magia": 1}},
        {"texto": "Guerreros esbeltos de armaduras ornamentadas que convierten la guerra en arte",
         "pesos": {"unico-emperors-children": 6, "exceso": 1}},
        {"texto": "Acróbatas enmascarados que danzan entre disparos imposibles",
         "pesos": {"unico-harlequins": 6, "teatral": 1, "rapido": 1}},
        {"texto": "Drones tácticos y armaduras de crisis disparando en perfecta sincronía",
         "pesos": {"unico-tau-empire": 6, "drones": 1, "tecnologico": 1}},
        {"texto": "Legiones de metal eterno reparándose solas bajo una luz verdosa",
         "pesos": {"unico-necrones": 6, "metal": 1, "tecnologico": 1}},
        {"texto": "Héroes dorados que caen del cielo como estrellas",
         "pesos": {"unico-stormcast-eternals": 6, "celestial": 1, "orden": 1}},
        {"texto": "Hordas de orkos gritando WAAAGH! con chatarra brillante",
         "pesos": {"unico-orkos": 6, "waaagh": 1, "humor": 1}},
        {"texto": "Enjambre biológico devorando todo a su paso",
         "pesos": {"unico-tiranidos": 6, "biomasa": 1, "horror": 1}},
        {"texto": "Caballeros blindados de casas nobles pilotando máquinas colosales",
         "pesos": {"unico-imperial-knights": 6, "gigante": 1, "premium": 1}},
        {"texto": "Inquisidores y sus séquitos en misiones de espionaje galáctico",
         "pesos": {"unico-inquisicion": 6, "secreto": 1}},
        {"texto": "Hombres-rata paranoicos con máquinas enloquecidas",
         "pesos": {"unico-skaven": 6, "rata": 1, "humor": 1}},
        {"texto": "Brujas elfas de armaduras oscuras en rituales de sangre",
         "pesos": {"unico-daughters-of-khaine": 6, "sangre": 1, "ritual": 1}},
        {"texto": "Elfos marinos que cabalgan mareas y roban almas",
         "pesos": {"unico-idoneth-deepkin": 6, "oceano": 1, "magia": 1}},
        {"texto": "Espectros flotantes que atraviesan muros y congelan el aire",
         "pesos": {"unico-nighthaunt": 6, "espectro": 1, "muerte": 1}},
    ]
}

idx = next((i for i, p in enumerate(quiz["preguntas"]) if p["id"] == "q11"), None)
if idx is None:
    quiz["preguntas"].append(Q11)
    print("patch_quiz_q11_final: q11 no existía, añadida.")
else:
    quiz["preguntas"][idx] = Q11
    print("patch_quiz_q11_final: q11 reemplazada por la versión de 15 respuestas.")

Q.write_text(json.dumps(quiz, ensure_ascii=False, indent=2), encoding="utf-8")