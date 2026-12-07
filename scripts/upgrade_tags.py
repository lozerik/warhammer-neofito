"""Sobrescribe tags_quiz de todas las facciones matrices con un set bien diseñado.
Idempotente. Ejecución: python scripts/upgrade_tags.py
"""
import json
import unicodedata
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
F = DATA / "factions.json"
data = json.loads(F.read_text(encoding="utf-8-sig"))

MAPA_GRUPO = {"imperium": "orden", "orden": "orden", "caos": "caos",
              "xenos": "xenos", "muerte": "muerte", "destruccion": "destruccion"}

# Tags de estilo/economia/estética por slug. Añade un tag 'unico-{slug}' para
# garantizar alcanzabilidad vía la pregunta q11 del quiz.
ESTILO = {
    "space-marines": ["melee","disparo","elite"],
    "adeptus-custodes": ["melee","elite","premium"],
    "adepta-sororitas": ["disparo","horda","fe"],
    "astra-militarum": ["disparo","horda","economico","tanques"],
    "adeptus-mechanicus": ["disparo","tecnologico","ritual"],
    "imperial-knights": ["aguante","elite","premium","gigante"],
    "grey-knights": ["melee","magia","elite","demonios"],
    "deathwatch": ["melee","disparo","elite","xenos"],
    "inquisicion": ["tramas","elite","economico","secreto"],
    "chaos-space-marines": ["melee","disparo","traicion"],
    "death-guard": ["aguante","horda","plaga"],
    "thousand-sons": ["magia","disparo","elite","rubí"],
    "world-eaters": ["melee","horda","salvaje","furia"],
    "emperors-children": ["melee","rapido","elite","exceso"],
    "chaos-daemons": ["magia","melee","horda","inmaterial"],
    "chaos-knights": ["aguante","elite","premium","corrupto"],
    "orkos": ["melee","horda","economico","humor","chatarra"],
    "aeldari": ["rapido","disparo","elite","elegante","camino"],
    "drukhari": ["rapido","melee","elite","oscuridad"],
    "harlequins": ["rapido","melee","elite","teatral","acrobata"],
    "ynnari": ["rapido","magia","muerte","espectral"],
    "necrones": ["aguante","disparo","tecnologico","metal"],
    "tau-empire": ["disparo","tecnologico","drones","diplomacia"],
    "tiranidos": ["melee","horda","horror","biomasa"],
    "genestealer-cults": ["tramas","aguante","horda","infiltracion"],
    "leagues-of-votann": ["disparo","aguante","tecnologico","kin"],
    "stormcast-eternals": ["melee","elite","celestial","reforzado"],
    "cities-of-sigmar": ["disparo","horda","aguante","regimiento"],
    "sylvaneth": ["magia","aguante","bosque","espiritu"],
    "daughters-of-khaine": ["melee","rapido","ritual","sangre"],
    "idoneth-deepkin": ["disparo","rapido","magia","oceano"],
    "fyreslayers": ["melee","aguante","elite","runas"],
    "kharadron-overlords": ["disparo","tecnologico","aguante","volador"],
    "seraphon": ["magia","disparo","aguante","lagarto"],
    "lumineth-realm-lords": ["disparo","magia","elite","luminoso"],
    "soulblight-gravelords": ["aguante","horda","melee","vampiro"],
    "nighthaunt": ["horda","rapido","economico","espectro"],
    "flesh-eater-courts": ["melee","horda","horror","canibal"],
    "ossiarch-bonereapers": ["aguante","melee","elite","hueso"],
    "blades-of-khorne": ["melee","horda","salvaje","latón"],
    "disciples-of-tzeentch": ["magia","disparo","tramas","cambio"],
    "hedonites-of-slaanesh": ["rapido","melee","exceso","elegante"],
    "maggotkin-of-nurgle": ["aguante","horda","plaga","jovial"],
    "slaves-to-darkness": ["melee","aguante","salvaje","bárbaro"],
    "skaven": ["horda","disparo","tramas","economico","humor","rata"],
    "beasts-of-chaos": ["melee","horda","salvaje","bestia"],
    "gloomspite-gitz": ["tramas","horda","humor","economico","luna"],
    "orruk-warclans": ["melee","horda","salvaje","waaagh"],
    "ogor-mawtribes": ["melee","aguante","elite","humor","hambre"],
    "sons-of-behemat": ["aguante","elite","premium","gigante"],
}


def norm(s):
    return unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower().strip()


cambiadas = 0
for fac in data["facciones"]:
    if fac.get("parent"):
        continue
    grupo = norm(fac.get("grupo", ""))
    slug = fac["slug"]
    nuevo = {
        MAPA_GRUPO.get(grupo, grupo), grupo,
        norm(fac.get("universo")), norm(fac.get("dificultad")),
        f"unico-{slug}",  # respaldo de alcanzabilidad para q11
    }
    nuevo |= {norm(t) for t in fac.get("tono", [])}
    nuevo |= {norm(t) for t in ESTILO.get(slug, [])}
    nuevo.discard("")
    nuevo_sorted = sorted(nuevo)
    if nuevo_sorted != sorted(norm(t) for t in fac.get("tags_quiz", [])):
        fac["tags_quiz"] = nuevo_sorted
        cambiadas += 1

F.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"upgrade_tags: {cambiadas} facciones normalizadas (total {sum(1 for f in data['facciones'] if not f.get('parent'))} matrices).")