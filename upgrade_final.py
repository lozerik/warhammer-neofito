import json
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"

# ------------------------------------------------------------------
# 1) FACCIONES 40K (se añaden a factions.json si no existen)
# ------------------------------------------------------------------
def fac(slug, nombre, lema, grupo, lore, estilo, tono, dif,
        accent, accent2, relacionadas=None, subfacciones=None,
        libros=None, producto="", juegos=None, esquema="", modelo="",
        pmin=45, pmax=150):
    return {
        "slug": slug, "nombre": nombre, "lema": lema,
        "universo": "40k", "grupo": grupo, "lore": lore,
        "estilo_juego": estilo, "tono": tono,
        "tags_quiz": [grupo.lower(), tono[0].lower() if tono else "orden"],
        "dificultad": dif,
        "color": {"accent": accent, "accent2": accent2,
                  "gradiente": f"linear-gradient(160deg,#0a0a12,{accent})"},
        "relacionadas": relacionadas or [],
        "subfacciones": subfacciones or [],
        "empezar": {
            "libros": libros or [], "producto": producto,
            "videojuegos": juegos or [], "media": ["Warhammer+"],
            "pintura": {"esquema": esquema, "primer_modelo": modelo},
            "presupuesto": {"min": pmin, "max": pmax, "moneda": "€",
                            "consejos": ["Consulta precios orientativos"]}
        }
    }

facciones_40k = [
    fac("adeptus-custodes","Adeptus Custodes","Somos la respuesta del Emperador","Imperium",
        "Diez mil guardianes dorados, creados uno a uno por el propio Emperador. Cada Custodio es una obra mañera diseñada para superar a cualquier Astartes. Solo juran lealtad al Trono Dorado.",
        "Élite pura: pocas miniaturas, cada una letal y muy dura.",["majestuoso","solemne"],"medio",
        "#e6c15c","#8e2f2f",["space-marines","adepta-sororitas","inquisicion"],[],
        ["The Master of Mankind"],"Combat Patrol: Adeptus Custodes (~135 €)",["Space Marine 2"],
        "Dorado metálico con lavatura marrón","Custodian Guard",55,190),
    fac("adepta-sororitas","Adepta Sororitas","La fe es mi escudo, la furia mi espada","Imperium",
        "Órdenes de guerreras sagradas que luchan con bólters, lanzallamas y una devoción que roza el fanatismo. Son la respuesta del Imperio a la herejía interna: fuego purificador.",
        "Disparo a media distancia con unidades móviles y actos de fe.",["heroico","gótico"],"principiante",
        "#d4a373","#8e2f2f",["astra-militarum","inquisicion","space-marines"],[],
        ["Faith and Fire"],"Combat Patrol: Adepta Sororitas (~135 €)",["Darktide","Battlesector"],
        "Hueso con lavatura suave y rojo sangre","Hermanas de Batalla",45,150),
    fac("astra-militarum","Astra Militarum","El deber primero. La vida después","Imperium",
        "La Guardia Imperial no gana con héroes: gana con números. Billones de soldados con fusiles láser y una artillería capaz de borrar continentes. Cuando un regimiento cae, siempre hay otro.",
        "Hordas de infantería y tanques: potencia de fuego masiva.",["trágico","heroico"],"principiante",
        "#6b7f3e","#4a3c28",["adepta-sororitas","inquisicion","imperial-knights"],[],
        ["Gaunt's Ghosts: Primer y Único","Ciaphas Cain: Por el Emperador"],
        "Combat Patrol: Astra Militarum (~135 €)",["Darktide","Dawn of War II"],
        "Verde oliva o caqui con lavatura universal","Escuadrón de 10 Guardias",40,160),
    fac("adeptus-mechanicus","Adeptus Mechanicus","La carne es débil; el hierro es paciente","Imperium",
        "El Adeptus Mechanicus custodia el conocimiento técnico de la humanidad desde sus mundos forja rojos. Sus sacerdotes ingenieros veneran al Dios Máquina y marchan con skitarii aumentados.",
        "Disparo especializado y sinergias tecnológicas.",["misterioso","tecnológico"],"principiante",
        "#c14a3a","#3ddbb8",["astra-militarum","necrones","imperial-knights"],[],
        ["Mechanicum"],"Combat Patrol: Adeptus Mechanicus (~135 €)",["Mechanicus","Tacticus"],
        "Túnica roja con lavatura y metalizado","Rangers Skitarii",45,150),
    fac("imperial-knights","Caballeros Imperiales","El honor es la única armadura que no se rompe","Imperium",
        "Casas nobles que conservan los últimos tronos de guerra de la Edad de la Tecnología: máquinas colosales pilotadas por linajes que juran lealtad a su mundo y a sus alianzas.",
        "Ejército de 3 a 5 máquinas gigantes: pocas decisiones, mucho impacto.",["majestuoso","feudal"],"medio",
        "#b08d57","#4a3c28",["astra-militarum","adeptus-mechanicus","chaos-knights"],[],
        ["Relatos de las Casas en la Era Indomitus"],"Caja de 1 Caballero (~45-55 €)",["Battlesector","Tacticus"],
        "Blanco hueso o gris con heráldica de tu Casa","Caballero Armiger",50,180),
    fac("grey-knights","Grey Knights","Nadie permanece inocente","Imperium",
        "El último secreto del Imperio: un capítulo entero de psíquicos entrenados para una sola guerra, la de los demonios. Sus victorias casi nunca se recuerdan.",
        "Élite psíquica pequeña y versátil: teleportación y fuego bendito.",["sombrío","místico"],"avanzado",
        "#aab7c4","#4a6785",["space-marines","chaos-daemons","inquisicion"],[],
        ["Malleus"],"Combat Patrol: Grey Knights (~135 €)",["Chaos Gate - Daemonhunters"],
        "Gris plateado con lavatura azulada","Escuadra Strike Squad",50,150),
    fac("deathwatch","Deathwatch","La vigilia no termina jamás","Imperium",
        "Cuando una amenaza xenos es demasiado grave para un solo capítulo, la Deathwatch responde. Marines veteranos de cien capítulos cazan alienígenas en equipos pequeños y letales.",
        "Escuadras pequeñas de especialistas: munición especial y flexibilidad.",["sombrío","frontera"],"medio",
        "#8e9aa7","#2b2b2b",["space-marines","inquisicion","genestealer-cults"],[],
        ["Trilogía The Outer Dark"],"Combat Patrol: Deathwatch (~135 €)",["Kill Team","Tacticus"],
        "Negro y plata con el hombro de tu capítulo","Escuadra Kill Team",45,140),
    fac("inquisicion","Inquisición / Agents of the Imperium","No hay inocentes, solo grados de culpa","Imperium",
        "La Inquisición no es un ejército: es una licencia para hacer lo que haga falta. Inquisidores con autoridad ilimitada persiguen herejía, mutación y xenos con séquitos variados.",
        "Ejército personalizado: eliges agentes de otras facciones bajo tu Inquisidor.",["sombrío","conspirativo"],"avanzado",
        "#9c6b9e","#c8a24a",["adepta-sororitas","grey-knights","deathwatch"],[],
        ["Trilogía Eisenhorn"],"Caja Agents of the Imperium (~40 €)",["Rogue Trader","Darktide"],
        "Negro, púrpura y dorado con símbolos del ordo","El Inquisidor de la caja",40,120),
    fac("chaos-space-marines","Chaos Space Marines","El Imperio arderá, y nosotros encenderemos la mecha","Caos",
        "Hace diez mil años, la mitad de las Legiones del Emperador se volvió contra él. Los supervivientes quedaron atrapados en el Ojo del Terror, buscando el favor de los Dioses Oscuros.",
        "Como los Marines leales pero más sucio: traición y marcas de los dioses.",["sombrío","trágico"],"medio",
        "#7a2f2f","#4a1f5e",["space-marines","death-guard","thousand-sons","world-eaters","emperors-children","chaos-daemons"],
        ["word-bearers","night-lords","iron-warriors","alpha-legion"],
        ["Talon of Horus","The First Heretic"],"Combat Patrol: Chaos Space Marines (~135 €)",["Space Marine 2","Battlesector"],
        "Base oscura con bordes oxidados e iconos del Caos","Legionarios del Caos",45,160),
    fac("death-guard","Death Guard","La plaga es paciente","Caos",
        "La Séptima Legión siguió a Mortarion en su traición y se entregó a Nurgle para sobrevivir. Ahora marchan hinchados de plaga, sin dolor ni miedo, sembrando enfermedades.",
        "El ejército más duro a corta distancia: ignora daño y gana por desgaste.",["sombrío","podrido"],"principiante",
        "#8a9a5b","#4a5e3a",["chaos-space-marines","chaos-daemons"],[],
        ["Mortarion: The Pale King"],"Combat Patrol: Death Guard (~135 €)",["Space Marine 2","Chaos Gate"],
        "Verde pálido con lavatura marrón y moho","Escuadra de Plague Marines",45,155),
    fac("thousand-sons","Thousand Sons","El conocimiento es poder; custódialo bien","Caos",
        "Los Hijos de Magnus buscaban el conocimiento por encima de todo. Tras su caída, encerraron sus almas en armaduras de rubí. Ahora son hechiceros inmortales al servicio de Tzeentch.",
        "Magia y disparo psíquico: hechizos que doblan la partida.",["místico","majestuoso"],"medio",
        "#2f5fae","#c8a24a",["chaos-space-marines","chaos-daemons"],[],
        ["A Thousand Sons"],"Combat Patrol: Thousand Sons (~135 €)",["Chaos Gate","Tacticus"],
        "Azul profundo con dorado en bordes y rubíes","Rubric Marines",50,160),
    fac("world-eaters","World Eaters","Sangre para el Dios de la Sangre","Caos",
        "Los Devoradores de Mundos de Angron nunca quisieron ser nada más que furia. Los Clavos del Carnicero les niegan cualquier emoción que no sea la ira.",
        "Carga frontal constante: el ejército más fácil de entender.",["salvaje","violento"],"principiante",
        "#d0422f","#c8a24a",["chaos-space-marines","chaos-daemons"],[],
        ["Betrayer"],"Combat Patrol: World Eaters (~135 €)",["Space Marine 2","Tacticus"],
        "Rojo sangre con latón y cráneos","Escuadra de Khorne Berzerkers",45,150),
    fac("emperors-children","Emperor's Children","La perfección exige sacrificio; el tuyo","Caos",
        "La Tercera Legión buscaba la perfección en todo. Esa búsqueda los llevó a Slaanesh. Hoy son los Hijos del Ruido: guerreros que convierten la batalla en un concierto de gritos.",
        "Velocidad y duelo: unidades rápidas que buscan el combate perfecto.",["excesivo","estético"],"medio",
        "#b565c7","#c8a24a",["chaos-space-marines","chaos-daemons"],[],
        ["Fulgrim"],"Combat Patrol: Emperor's Children (~135 €)",["Space Marine 2","Tacticus"],
        "Púrpura y rosa con dorado","Noise Marines",45,150),
    fac("chaos-daemons","Chaos Daemons","Los Dioses Oscuros siempre cobran","Caos",
        "Cuando la Disformidad se derrama sobre la realidad, llegan ellos: legiones de demonios de los cuatro dioses. Solo necesitan una grieta por la que entrar y un mundo que devorar.",
        "Hordas temáticas por dios: cada una juega distinto.",["horror","fantástico"],"medio",
        "#c04a4a","#4a1f5e",["chaos-space-marines","death-guard","thousand-sons","world-eaters","emperors-children"],[],
        ["Antologías de los Dioses Oscuros"],"Combat Patrol: Daemons (~135 €)",["Chaos Gate","Tacticus"],
        "Elige un dios y su paleta","Bloodletters",40,150),
    fac("chaos-knights","Chaos Knights","Nuestros juramentos murieron; nuestro hambre, no","Caos",
        "Donde una Casa jurada al Imperio se rompe, nace una Casa Traidora. Tronos de guerra corrompidos por pactos oscuros, pilotados por linajes que cambiaron el honor por poder.",
        "Igual que los Caballeros Imperiales pero con marcas del Caos.",["corrupto","feudal"],"avanzado",
        "#7d3b3b","#2b2b2b",["imperial-knights","chaos-space-marines"],[],
        ["Relatos de Casas Traidoras"],"Caja de 1 Caballero del Caos (~45-55 €)",["Battlesector"],
        "Metal oscuro con óxidos e iconos caóticos","Caballero Despojo",50,170),
    fac("orkos","Orkos","¡WAAAGH!","Xenos",
        "Los orkos no necesitan motivo para luchar: pelear es el motivo. Son una marea verde de músculo, chatarra y fe en sí misma. Cuanto más ganan, más crecen... literalmente.",
        "Horda barata y resistente: muchísimas minis y cuerpo a cuerpo caótico.",["salvaje","humorístico"],"principiante",
        "#5f8a3d","#c8a24a",["tiranidos","astra-militarum","genestealer-cults"],[],
        ["Warboss"],"Combat Patrol: Orks (~135 €)",["Shootas Blood & Teef!","Dawn of War","Tacticus"],
        "Verde piel con lavatura marrón y ropa roja","Escuadra de Boyz",40,150),
    fac("aeldari","Aeldari (Craftworlds)","Caminamos el filo entre la ruina y la esperanza","Xenos",
        "Una especie antigua que gobernó la galaxia y casi se exterminó por aburrimiento. Hoy son refugiados en Mundos Astronave, siguiendo el Camino para no caer en los excesos.",
        "Movimiento y precisión: ejércitos rápidos y frágiles.",["elegante","trágico"],"avanzado",
        "#7a4bb8","#c8a24a",["drukhari","harlequins","ynnari"],
        ["ulthwe","iyanden","biel-tan","alaitoc","saim-hann"],
        ["Path of the Warrior"],"Combat Patrol: Aeldari (~135 €)",["Dawn of War","Battlesector","Gladius"],
        "Blanco o gris con el color de tu Mundo Astronave","Guardianes Defensores",45,160),
    fac("drukhari","Drukhari","El dolor es un arte; sé nuestro lienzo","Xenos",
        "Los Oscuros rechazaron el Camino. Desde Commorragh lanzan incursiones para capturar esclavos: su sociedad necesita el sufrimiento ajeno para mantenerse viva.",
        "Velocidad extrema y pegada de primer turno.",["oscuro","elegante"],"avanzado",
        "#4f2f6b","#3ddbb8",["aeldari","harlequins","ynnari"],[],
        ["Path of the Dark Eldar"],"Combat Patrol: Drukhari (~135 €)",["Battlesector","Tacticus"],
        "Morados fríos con detalles en verde tóxico","Guerreros de Cábala",45,155),
    fac("harlequins","Harlequins","La última función siempre es la mejor","Xenos",
        "Los Arlequines son la orden más antigua de los Aeldari: guerreros-acróbatas que sirven al Dios que Ríe y custodian los Portales de la Telaraña.",
        "Movimiento imposible: unidades que bailan entre disparos.",["teatral","místico"],"avanzado",
        "#d9d9d9","#7a4bb8",["aeldari","drukhari","ynnari"],[],
        ["Antologías de la Telaraña"],"Caja de Troupe (~35-45 €)",["Warhammer+"],
        "Rombos en blanco y negro con máscara de color","Troupe de 5",40,130),
    fac("ynnari","Ynnari","Que despierte el Dios de los Muertos","Xenos",
        "Los emisarios de Ynnead, el dios Aeldari que está despertando del reino de los muertos. Reclutan almas de todas las sendas para que su dios nazca.",
        "Mezcla de unidades Aeldari y Drukhari con resurrección.",["místico","fúnebre"],"avanzado",
        "#9fb0c8","#4f2f6b",["aeldari","drukhari","harlequins"],[],
        ["Trilogía del Camino (volumen final)"],"Cajas de Aeldari y Drukhari",["Warhammer+"],
        "Gris hueso con gris azulado y detalles espectrales","Una caja de Aeldari en paleta Ynnari",45,150),
    fac("necrones","Necrones","Los cuerpos mueren. El metal es eterno","Xenos",
        "Los amos originales de la galaxia despertaron de un sueño de sesenta millones de años y encontraron la casa ocupada. Sus cuerpos se reparan solos y sus armas deshacen la materia.",
        "Avance implacable: unidades duras que se regeneran.",["imparable","antiguo"],"principiante",
        "#3ddbb8","#0e6f5c",["tiranidos","adeptus-mechanicus","astra-militarum"],
        ["szarekhan","nihilakh","novokh","mephrit","sautekh"],
        ["Lords of Silence"],"Combat Patrol: Necrons (~135 €)",["Mechanicus","Battlesector","Tacticus"],
        "Metal plateado con lavatura negra y verde energía","5 Guerreros Necrones",45,140),
    fac("tau-empire","T'au Empire","Por el Bien Supremo","Xenos",
        "Una especie joven que descubrió el viaje espacial hace seis mil años y casi se destruye antes de unirse bajo el Bien Supremo. Ofrecen a las demás razas un lugar en su imperio... o su artillería.",
        "Disparo a larga distancia puro: armaduras de crisis y drones.",["tecnológico","optimista"],"principiante",
        "#3f7fbf","#d9d9d9",["astra-militarum","genestealer-cults","orkos"],
        ["tau-sept","viorla","dalyth","borkan","farsight-enclaves"],
        ["Farsight: Crisis of Faith"],"Combat Patrol: T'au Empire (~135 €)",["Dawn of War","Gladius","Tacticus"],
        "Azul claro con blanco y detalles del septo","Fire Warriors",45,160),
    fac("tiranidos","Tiránidos","El hambre no negocia","Xenos",
        "No son un ejército: son un hambre. Vienen de fuera de la galaxia, guiados por una Mente Enjambre que solo busca biomasa. Cada mundo que devoran se convierte en materia prima.",
        "Enjambre: muchas criaturas baratas que saturan.",["horror","biológico"],"principiante",
        "#8e44ad","#5e2a80",["genestealer-cults","orkos","necrones"],
        ["leviathan","behemoth","kraken"],
        ["The Devastation of Baal"],"Combat Patrol: Tyranids (~135 €)",["Battlesector","Space Marine 2"],
        "Caparazón morado o rojo con quitina hueso","Escuadra de Guerreros Tiránidos",45,170),
    fac("genestealer-cults","Genestealer Cults","La estrella hambrienta se acerca","Xenos",
        "Primero llega el abrazo: un beso psíquico que convierte la lealtad en fe. Durante generaciones el culto crece bajo las minas hasta que se alza en revolución.",
        "Emboscada y ocultación: unidades que salen de reservas.",["conspirativo","horror"],"medio",
        "#8a5aa0","#4a3c28",["tiranidos","astra-militarum","deathwatch"],[],
        ["Antologías de cultos"],"Combat Patrol: Genestealer Cults (~135 €)",["Kill Team","Tacticus"],
        "Ropa de faena con morado en los infectados","Neófitos híbridos",45,145),
    fac("leagues-of-votann","Leagues of Votann","El contrato se cumple","Xenos",
        "Los Kin: descendientes de colonos humanos perdidos, cuidados durante milenios por mentes-ancestro llamadas Votann. Son mineros, comerciantes y artilleros profesionales.",
        "Disparo duro y sinergias de contrato.",["pragmático","industrial"],"medio",
        "#c8862e","#6b7f3e",["adeptus-mechanicus","tau-empire"],[],
        ["Relatos de los Kin en la Era Indomitus"],"Combat Patrol: Leagues of Votann (~135 €)",["Tacticus"],
        "Armaduras grises con el color de tu Liga","Einhyr Hearthguard",45,150),
]

factions_file = DATA / "factions.json"
data = json.loads(factions_file.read_text(encoding="utf-8-sig"))
existing = {f["slug"] for f in data["facciones"]}
added = 0
for f in facciones_40k:
    if f["slug"] not in existing:
        data["facciones"].append(f)
        existing.add(f["slug"])
        added += 1
factions_file.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"[1/3] Facciones 40K añadidas: {added}. Total facciones: {len(data['facciones'])}")

# ------------------------------------------------------------------
# 2) LIBROS (sobrescribe books.json)
# ------------------------------------------------------------------
def lib(slug, titulo, autor, universo, saga, orden, facciones, nivel,
        sinopsis, donde, tags, paginas=400):
    return {"slug": slug, "titulo": titulo, "autor": autor, "universo": universo,
            "saga": saga, "orden_en_saga": orden, "facciones": facciones,
            "nivel": nivel, "sinopsis": sinopsis, "donde_empezar": donde,
            "tags": tags, "paginas_estimadas": paginas, "portada": None}

libros = [
    lib("horus-rising","Horus Rising","Dan Abnett","heresy","The Horus Heresy",1,["space-marines","chaos-space-marines"],"novato","Horus, hijo favorito del Emperador, acaba de ganar la mayor guerra del Imperio. Todo empieza a torcerse en Davin.","Es la primera novela de la saga: el punto de partida natural.",["guerra-civil","lealtad","traición"]),
    lib("false-gods","False Gods","James Swallow","heresy","The Horus Heresy",2,["space-marines","chaos-space-marines"],"novato","La verdad sobre Davin empieza a filtrarse. Loken intenta encontrar respuestas donde la fe imperial se enfrenta a algo más antiguo.","Continúa directamente a Horus Rising.",["fe","duda","conspiración"],380),
    lib("galaxy-in-flames","Galaxy in Flames","Ben Counter","heresy","The Horus Heresy",3,["space-marines","chaos-space-marines"],"intermedio","La guerra civil estalla por fin. Horus se muestra tal como es, y la galaxia arde con él.","Tercer tomo de la trilogía inicial.",["guerra-civil","batallas","caída"],420),
    lib("fulgrim","Fulgrim","Graham McNeill","heresy","The Horus Heresy",5,["chaos-space-marines","emperors-children"],"intermedio","La caída más hermosa y la más espantosa: los Hijos del Emperador persiguen la perfección hasta el extremo.","Historia autocontenida de una Legión.",["caída","exceso","tragedia"]),
    lib("a-thousand-sons","A Thousand Sons","Graham McNeill","heresy","The Horus Heresy",12,["chaos-space-marines","thousand-sons","space-wolves"],"intermedio","Magnus el Rojo intenta advertir al Emperador con magia. El precio de avisar es perderlo todo.","Historia autocontenida de una Legión.",["tragedia","magia","caída"],420),
    lib("the-first-heretic","The First Heretic","Aaron Dembski-Bowden","heresy","The Horus Heresy",14,["chaos-space-marines","word-bearers"],"intermedio","¿Quién encendió realmente la Herejía? Los Portadores de la Palabra fueron humillados, y de esa humillación nació un evangelio.","Clave para entender el Caos.",["fe","traición","origen"],420),
    lib("know-no-fear","Know No Fear","Dan Abnett","heresy","The Horus Heresy",19,["space-marines","chaos-space-marines","ultramarines","iron-warriors"],"intermedio","Calth recibe una visita de los Iron Warriors. Es una trampa que redefine lo que significa perder una Legión en horas.","Autocontenida, una de las mejores de la saga.",["traición","masacre","guerra-total"]),
    lib("betrayer","Betrayer","Chris Wraight","heresy","The Horus Heresy",24,["chaos-space-marines","world-eaters","space-wolves"],"veterano","Angron y los Devoradores de Mundos descienden sobre Nuceria. Un libro brutal, ruidoso y doloroso.","Para quien ya domina el universo.",["violencia","caída","tragedia"],420),
    lib("master-of-mankind","The Master of Mankind","Aaron Dembski-Bowden","heresy","The Horus Heresy",40,["adeptus-custodes","space-marines","chaos-space-marines"],"veterano","Un libro sobre el Emperador narrado por sus Custodes. ¿Qué es en realidad? ¿Por qué construyó lo que construyó?","Para lectores veteranos.",["emperador","custodes","verdad"],420),
    lib("the-solar-war","The Solar War","John French","heresy","Siege of Terra",1,["space-marines","adeptus-custodes","chaos-space-marines","adeptus-mechanicus"],"veterano","Terra es el tablero. Las flotas del Caos se aproximan al Sol. El primer tomo del asedio final.","Inicio de la sub-saga del Sitio de Terra.",["asedio","terra","épica"],480),
    lib("eisenhorn-xenos","Eisenhorn: Xenos","Dan Abnett","40k","Eisenhorn",1,["inquisicion"],"novato","Gregor Eisenhorn es un inquisidor de los buenos: persigue herejes sin perder la humanidad. Una de las puertas de entrada más queridas a 40K.","Punto de entrada natural a 40K.",["inquisición","thriller","detective"],380),
    lib("eisenhorn-malleus","Eisenhorn: Malleus","Dan Abnett","40k","Eisenhorn",2,["inquisicion","adepta-sororitas"],"intermedio","Eisenhorn se enfrenta a un demonio antiguo y debe elegir entre su deber y su conciencia.","Continúa a Xenos.",["inquisición","caída-moral","demonios"]),
    lib("eisenhorn-hereticus","Eisenhorn: Hereticus","Dan Abnett","40k","Eisenhorn",3,["inquisicion"],"veterano","Cierre de la trilogía. Eisenhorn es ahora él mismo un hereje a ojos de sus compañeros.","Continúa a Malleus.",["inquisición","caída-moral","exilio"],420),
    lib("gaunts-ghosts-first-and-only","Gaunt's Ghosts: First and Only","Dan Abnett","40k","Gaunt's Ghosts",1,["astra-militarum"],"novato","El coronel-comisario Ibram Gaunt manda un regimiento que ya no existe oficialmente: los Fantasmas de Tanith.","Ideal para entrar en el Astra Militarum.",["hermandad","guerra","pérdida"],380),
    lib("gaunts-ghosts-ghostmaker","Gaunt's Ghosts: Ghostmaker","Dan Abnett","40k","Gaunt's Ghosts",2,["astra-militarum"],"intermedio","Los Fantasmas de Tanith se enfrentan a batallas que los marcarán para siempre.","Continúa a First and Only.",["hermandad","guerra","memoria"]),
    lib("gaunts-ghosts-necropolis","Gaunt's Ghosts: Necropolis","Dan Abnett","40k","Gaunt's Ghosts",3,["astra-militarum"],"intermedio","Los Fantasmas llegan a Vervunhive, una colmena asediada. Uno de los asedios más épicos de la saga.","Continúa a Ghostmaker.",["asedio","hermandad","guerra"],420),
    lib("ciaphas-cain-for-the-emperor","Ciaphas Cain: For the Emperor","Sandy Mitchell","40k","Ciaphas Cain",1,["astra-militarum","tiranidos"],"novato","Ciaphas Cain es el héroe más cobarde del Imperio: sobrevive a todo porque intenta huir de todo. La serie más divertida de Black Library.","Tono ligero y humorístico.",["humor","supervivencia","ligero"],380),
    lib("ciaphas-cain-death-or-glory","Ciaphas Cain: Death or Glory","Sandy Mitchell","40k","Ciaphas Cain",2,["astra-militarum","orkos"],"novato","Cain intenta llevar una vida tranquila en un mundo periférico... hasta que los orkos invaden.","Se puede leer casi por separado.",["humor","supervivencia","orkos"]),
    lib("cawl-the-great-work","Belisarius Cawl: The Great Work","Guy Haley","40k","Belisarius Cawl",1,["adeptus-mechanicus","necrones"],"novato","Cawl viaja al pasado lejano para buscar respuestas sobre los Necrones y los C'tan. Ciencia ficción con corazón y humor mecánico.","Ideal para conocer el Mechanicus y los Necrones.",["aventura","techno-thriller","descubrimiento"],380),
    lib("path-of-the-warrior","Path of the Warrior","Gav Thorpe","40k","Path of the Eldar",1,["aeldari","ulthwe"],"intermedio","La trilogía del Camino: tres Aeldari de un mundo astronave prueban las sendas de su cultura.","Primera novela de la trilogía.",["cultura","camino","drama"],380),
    lib("path-of-the-dark-eldar","Path of the Dark Eldar","Gav Thorpe","40k","Path of the Dark Eldar",1,["drukhari"],"intermedio","Commorragh, la ciudad de los mil portales. Tres Oscuros exploran sus cábala, sus excesos y sus secretos.","Trilogía autocontenida.",["cultura","oscuridad","drama"],380),
    lib("the-devastation-of-baal","The Devastation of Baal","Guy Haley","40k","Space Marine Battles",1,["space-marines","blood-angels","tiranidos"],"intermedio","La Flota Enjambre Leviathan alcanza Baal, el mundo natal de los Blood Angels. Una de las batallas más desgarradoras de 40K.","Puente entre 40K clásico y moderno.",["asedio","tragedia","tiránidos"]),
    lib("lords-of-silence","Lords of Silence","Chris Wraight","40k","Novelas independientes",1,["chaos-space-marines"],"intermedio","Una banda de Marines del Caos recibe una misión rutinaria: investigar un mundo humano. Lo que encuentran no tiene nada de rutinario.","Novela autocontenida.",["caos","guerra","perspectiva"],380),
    lib("warboss","Warboss","Guy Haley","40k","Novelas independientes",1,["orkos"],"intermedio","La historia de un Warboss orko que quiere pelear en la batalla más grande de la historia. Humor, violencia y cultura orka.","Perfecta para una tarde.",["humor","caos","WAAAGH"],380),
    lib("farsight-crisis-of-faith","Farsight: Crisis of Faith","Josh Reynolds","40k","Novelas independientes",1,["tau-empire","farsight-enclaves"],"novato","El comandante Farsight y sus enclaves disidentes: la historia de cómo los T'au más críticos rompieron con la doctrina oficial.","Ideal para entender el cisma t'au.",["disidencia","política","fe"],380),
    lib("soul-wars","Soul Wars","Josh Reynolds","aos","Novelas independientes",1,["stormcast-eternals","nighthaunt","soulblight-gravelords"],"novato","La guerra por las almas estalla: los Stormcast Eternals se enfrentan a las legiones de Nagash en Shyish. La puerta de entrada oficial a AoS.","La novela introductoria perfecta a AoS.",["guerra-por-almas","shyish","muerte"],380),
    lib("realmslayer","Realmslayer","David Guymer","aos","Novelas independientes",1,["stormcast-eternals","skaven"],"intermedio","Gotrek Gurnisson, el mataslayer del Mundo Que Fue, despierta en un reino que no reconoce. Conecta Fantasy con AoS.","Para quien ha leído Gotrek & Felix.",["aventura","skaven","resurrección"]),
    lib("mortal-gods","Mortal Gods","Darius Hinks","aos","Novelas independientes",1,["cities-of-sigmar","slaves-to-darkness"],"novato","Una ciudad de Sigmar asediada por los Slaves to Darkness. Una historia de gente corriente haciendo lo imposible.","Autocontenida y fácil de seguir.",["asedio","humanos","resistencia"],380),
    lib("realmsgate-anthology","Realmsgate","Varios autores","aos","Antologías",1,["stormcast-eternals","cities-of-sigmar","skaven","sylvaneth"],"novato","Antología de relatos cortos que exploran distintos rincones de los Reinos Mortales. Perfecta para probar el tono de AoS.","Lecturas autocontenidas.",["antología","intro","variedad"]),
    lib("the-realmgate-wars","The Realmgate Wars","Varios autores","aos","Antologías",1,["stormcast-eternals","cities-of-sigmar","slaves-to-darkness","blades-of-khorne"],"intermedio","Trilogía que narra las guerras por el control de los Realmgates. Tres novelas que se leen juntas.","Trilogía autocontenida.",["guerra","realmgate","escala"],1200),
    lib("gotrek-and-felix-trollslayer","Gotrek & Felix: Trollslayer","William King","fantasy","Gotrek & Felix",1,["cities-of-sigmar","skaven"],"novato","Gotrek ha jurado morir de forma heroica; Felix ha jurado acompañarlo y escribirlo. Una de las sagas más queridas de Warhammer.","Primera novela de la saga, imprescindible.",["aventura","duo","humor-negro"],380),
    lib("gotrek-and-felix-skavenslayer","Gotrek & Felix: Skavenslayer","William King","fantasy","Gotrek & Felix",2,["cities-of-sigmar","skaven"],"intermedio","El dúo se enfrenta a los Skaven bajo una ciudad que no debería existir. Define a la raza skaven.","Continúa a Trollslayer.",["skaven","aventura","humor-negro"],380),
    lib("warhammer-crime-the-iron-star","Warhammer Crime: The Iron Star","Varios autores","40k","Warhammer Crime",1,["astra-militarum","inquisicion"],"novato","La ciudad de Mordant es el escenario de crímenes que solo un detective imperial puede resolver. Policíaco en 40K.","Primer libro de la saga.",["policíaco","misterio","mundos-colmena"],380),
    lib("space-marine-battles-anthology","Space Marine Battles","Varios autores","40k","Antologías",1,["space-marines"],"novato","Relatos cortos sobre los capítulos de los Marines Espaciales. Ideal para conocer a cada capítulo antes de decidir cuál pintar.","Relatos autocontenidos.",["antología","capítulos","intro"]),
    lib("tales-of-heresy","Tales of Heresy","Varios autores","heresy","The Horus Heresy",10,["space-marines","chaos-space-marines","adeptus-custodes"],"intermedio","Primera antología oficial de la saga. Relatos que rellenan los huecos entre las novelas principales.","Leer tras las primeras novelas.",["antología","profundización","heresy"]),
]

books_data = {
    "version": "2026.10",
    "esquema": "Cada libro tiene slug único, universo, saga, nivel y slugs de facciones existentes.",
    "niveles": {
        "novato": "Ideal para quien nunca ha leído Warhammer. Tramas autocontenidas y poca jerga.",
        "intermedio": "Requiere conocer el universo o haber leído algo antes.",
        "veterano": "Para lectores que ya dominan el lore. Tramas complejas."
    },
    "libros": libros
}
(DATA / "books.json").write_text(json.dumps(books_data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"[2/3] Libros escritos: {len(libros)}")

# ------------------------------------------------------------------
# 3) RUTAS DE LECTURA (sobrescribe reading-routes.json)
# ------------------------------------------------------------------
routes_data = {
    "version": "2026.10",
    "rutas": [
        {"id":"primeros-5","nombre":"Primeros 5 libros para empezar","universo":"cualquiera",
         "descripcion":"La ruta mínima para alguien que nunca ha leído nada de Warhammer. Cinco novelas autocontenidas, variadas y que no requieren saber nada antes.",
         "duracion_estimada":"Unas 10 semanas a ritmo tranquilo",
         "libros":["eisenhorn-xenos","gaunts-ghosts-first-and-only","ciaphas-cain-for-the-emperor","soul-wars","gotrek-and-felix-trollslayer"]},
        {"id":"ruta-40k","nombre":"Ruta 40K: del grimdark al universo completo","universo":"40k",
         "descripcion":"Para quien quiere conocer 40K en profundidad: thriller inquisitorial, guerra humana, tono ligero, ciencia ficción dura y cierre con los grandes protagonistas.",
         "duracion_estimada":"Unas 20 semanas",
         "libros":["eisenhorn-xenos","eisenhorn-malleus","gaunts-ghosts-first-and-only","ciaphas-cain-for-the-emperor","cawl-the-great-work","the-devastation-of-baal","lords-of-silence","path-of-the-warrior","eisenhorn-hereticus"]},
        {"id":"ruta-aos","nombre":"Ruta Age of Sigmar: de los reinos a la Skaventide","universo":"aos",
         "descripcion":"Para quien quiere entrar en Age of Sigmar desde cero. Empieza por la novela oficial de entrada y amplía a las facciones principales.",
         "duracion_estimada":"Unas 12 semanas",
         "libros":["soul-wars","realmsgate-anthology","mortal-gods","the-realmgate-wars","realmslayer","gotrek-and-felix-trollslayer"]},
        {"id":"ruta-caos","nombre":"Ruta Caos: de la caída a los Dioses Oscuros","universo":"heresy",
         "descripcion":"Para quien quiere entender el Caos por dentro: las caídas de las Legiones Traidoras y cómo los Dioses Oscuros reclutan almas.",
         "duracion_estimada":"Unas 10 semanas",
         "libros":["the-first-heretic","fulgrim","a-thousand-sons","betrayer","lords-of-silence"]},
        {"id":"herejia-de-horus","nombre":"Orden de lectura de la Herejía de Horus","universo":"heresy",
         "descripcion":"La ruta canónica para recorrer la saga completa: desde la Gran Cruzada hasta el Sitio de Terra. Incluye los tomos esenciales en orden narrativo oficial.",
         "duracion_estimada":"Entre 1 y 2 años, según ritmo",
         "libros":["horus-rising","false-gods","galaxy-in-flames","fulgrim","a-thousand-sons","the-first-heretic","know-no-fear","tales-of-heresy","betrayer","master-of-mankind","the-solar-war"]}
    ]
}
(DATA / "reading-routes.json").write_text(json.dumps(routes_data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"[3/3] Rutas de lectura escritas: {len(routes_data['rutas'])}")

print("\n✅ UPGRADE FINAL COMPLETO. Reinicia el servidor y recarga con Ctrl+F5.")