"""Upgrade 4a: facciones 40K completas."""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
DATA.mkdir(exist_ok=True)

factions_file = DATA / "factions.json"

# Cargar existente o crear nuevo
if factions_file.exists():
    data = json.loads(factions_file.read_text(encoding="utf-8"))
else:
    data = {"version": "2026.10", "facciones": []}

facciones_40k = [
  # ============ IMPERIUM ============
  {
    "slug": "space-marines", "nombre": "Space Marines", "lema": "«Solo en la muerte acaba el deber»",
    "universo": "40k", "grupo": "Imperium",
    "lore": "Los Space Marines son el arma definitiva del Imperio: guerreros creados a partir de la genética del Emperador, reclutados entre los mundos más duros y encerrados en servoarmaduras selladas. Cada uno vale como un ejército entero. Divididos en Capítulos de mil hermanos, siguen el Codex Astartes y una fe inquebrantable. Son héroes para el pueblo y armas desechables para el trono: la mejor esperanza de la humanidad y, a la vez, el recordatorio de hasta dónde llega su crueldad.",
    "estilo_juego": "Versátil y agresivo: tropas resistentes, élites espectaculares y muchas opciones tácticas. Perdona errores de novato.",
    "tono": ["heroico", "majestuoso", "gótico"],
    "tags_quiz": ["orden", "heroico", "élite", "melé", "disparo", "majestuoso"],
    "dificultad": "principiante",
    "color": {"accent": "#4f7dd1", "accent2": "#c8a24a", "gradiente": "linear-gradient(160deg,#0a1020,#2e5cb8)"},
    "relacionadas": ["adeptus-custodes", "grey-knights", "deathwatch", "chaos-space-marines", "astra-militarum"],
    "subfacciones": ["ultramarines", "blood-angels", "dark-angels", "space-wolves", "salamanders", "imperial-fists", "white-scars", "iron-hands", "raven-guard", "black-templars"],
    "empezar": {
      "libros": ["Horus Rising — Dan Abnett (inicio de la Herejía de Horus)", "Know No Fear — Graham McNeill"],
      "producto": "Combat Patrol: Space Marines (~135 €) o la caja Leviatán (~170 €) si la compartes con otro jugador",
      "videojuegos": ["Space Marine 2", "Boltgun", "Warhammer 40,000: Tacticus (gratuito)"],
      "media": ["Warhammer+ (animaciones y lore oficial)", "Guías de capítulos en YouTube"],
      "pintura": {"esquema": "Azul Ultramarines: base azul medio, lavatura oscura, luces con azul claro; detalles en dorado", "primer_modelo": "Escuadra de Intercesores: 5 minis, pocas piezas, superficies planas ideales para aprender"},
      "presupuesto": {"min": 45, "max": 170, "moneda": "€", "consejos": ["La caja Leviatán compartida sale a mitad de precio", "Segunda mano: los Marines son la facción más fácil de encontrar barata"]}
    }
  },
  {
    "slug": "adeptus-custodes", "nombre": "Adeptus Custodes", "lema": "«Somos la respuesta del Emperador a la pregunta que nadie se atreve a formular»",
    "universo": "40k", "grupo": "Imperium",
    "lore": "Diez mil guardianes dorados, creados uno a uno por el propio Emperador. No son un ejército: cada Custodio es una obra maestra diseñada para superar a cualquier Astartes. Solo juran lealtad al Trono Dorado, y ni los Altos Señores de Terra pueden darles órdenes. Casi nunca abandonan el Palacio Imperial; cuando lo hacen, es porque algo amenaza directamente la persona del Emperador… y lo que venga, va a morir.",
    "estilo_juego": "Élite pura: pocas miniaturas, cada una letal y muy dura. Se juega pensando cada movimiento.",
    "tono": ["majestuoso", "solemne"],
    "tags_quiz": ["orden", "élite", "melé", "caro", "majestuoso", "poco_tiempo"],
    "dificultad": "medio",
    "color": {"accent": "#e6c15c", "accent2": "#8e2f2f", "gradiente": "linear-gradient(160deg,#1a1408,#e6c15c)"},
    "relacionadas": ["space-marines", "adepta-sororitas", "inquisicion"],
    "subfacciones": [],
    "empezar": {
      "libros": ["The Master of Mankind — Aaron Dembski-Bowden (Herejía de Horus)"],
      "producto": "Combat Patrol: Adeptus Custodes (~135 €); ejército pequeño pero caro por miniatura",
      "videojuegos": ["Aparecen en Space Marine 2 y en el lore de Tacticus; sin juego propio todavía"],
      "media": ["Warhammer+: documentales de la Décima Legión dorada", "Audiodramas Black Library sobre el Palacio Imperial"],
      "pintura": {"esquema": "Dorado metálico con lavatura marrón y sombras moradas en grietas; rojo imperial en capas y gemas", "primer_modelo": "Custodian Guard: 3 minis con piezas grandes, perfectas para practicar dorados"},
      "presupuesto": {"min": 55, "max": 190, "moneda": "€", "consejos": ["Ejército pequeño = menos minis que pintar, pero cada una cuesta más", "Ideal si tienes poco tiempo y quieres calidad sobre cantidad"]}
    }
  },
  {
    "slug": "adepta-sororitas", "nombre": "Adepta Sororitas", "lema": "«La fe es mi escudo, la furia mi espada»",
    "universo": "40k", "grupo": "Imperium",
    "lore": "El Adepta Sororitas es el brazo armado de la fe imperial: órdenes de guerreras sagradas que luchan con bólters, lanzallamas y una devoción que roza el fanatismo. Sin implantes ni armaduras pesadas, confían en su entrenamiento, en sus reliquias y en milagros que a veces parecen reales. Son la respuesta del Imperio a la pregunta de qué pasa cuando su propia humanidad se aparta de la fe: fuego purificador.",
    "estilo_juego": "Disparo a media distancia con unidades de infantería móviles y actos de fe que cambian partidas.",
    "tono": ["heroico", "gótico", "fanático"],
    "tags_quiz": ["orden", "disparo", "heroico", "pintura_fácil", "horda"],
    "dificultad": "principiante",
    "color": {"accent": "#d4a373", "accent2": "#8e2f2f", "gradiente": "linear-gradient(160deg,#1c1410,#d4a373)"},
    "relacionadas": ["astra-militarum", "inquisicion", "space-marines"],
    "subfacciones": [],
    "empezar": {
      "libros": ["Faith and Fire — Dan Abnett"],
      "producto": "Combat Patrol: Adepta Sororitas (~135 €)",
      "videojuegos": ["Warhammer 40,000: Darktide (apariciones)", "Warhammer 40,000: Battlesector (facción jugable)"],
      "media": ["Warhammer+: cortos de las órdenes sagradas", "Novelas Black Library de la Eclesiarquía"],
      "pintura": {"esquema": "Hueso/blanco roto con lavatura suave, rojo sangre en detalles y pergamino en sellos de pureza", "primer_modelo": "Escuadra de Hermanas de Batalla: minis pequeñas y rápidas de pintar"},
      "presupuesto": {"min": 45, "max": 150, "moneda": "€", "consejos": ["Las minis de plástico son económicas en segunda mano", "Combat Patrol trae un ejército jugable completo desde el primer día"]}
    }
  },
  {
    "slug": "astra-militarum", "nombre": "Astra Militarum", "lema": "«El deber primero. La vida después»",
    "universo": "40k", "grupo": "Imperium",
    "lore": "La Guardia Imperial no gana con héroes: gana con números. Billones de soldados reclutados en un millón de mundos, armados con fusiles láser y una artillería capaz de borrar continentes. Las órdenes llegan desde Terra décadas después de dictadas, la esperanza de vida en primera línea se mide en horas y el castigo por retroceder es la ejecución. Y aun así, cuando un regimiento cae, siempre hay otro dispuesto a ocupar su lugar.",
    "estilo_juego": "Hordas de infantería y tanques: potencia de fuego masiva, saturación y órdenes que combinan unidades.",
    "tono": ["trágico", "heroico", "bélico"],
    "tags_quiz": ["orden", "disparo", "horda", "aguante", "barato", "trágico"],
    "dificultad": "principiante",
    "color": {"accent": "#6b7f3e", "accent2": "#4a3c28", "gradiente": "linear-gradient(160deg,#141608,#6b7f3e)"},
    "relacionadas": ["adepta-sororitas", "inquisicion", "imperial-knights"],
    "subfacciones": [],
    "empezar": {
      "libros": ["Gaunt's Ghosts: Primer y Único — Dan Abnett", "Ciaphas Cain: Por el Emperador — Sandy Mitchell (tono ligero)"],
      "producto": "Combat Patrol: Astra Militarum (~135 €); regimientos abundantes y baratos en segunda mano",
      "videojuegos": ["Warhammer 40,000: Darktide (juegas como guardia)", "Dawn of War II"],
      "media": ["Warhammer+: series sobre regimientos famosos", "Audiodramas de Gaunt's Ghosts (Black Library)"],
      "pintura": {"esquema": "Verde oliva o caqui con lavatura universal; rostros sencillos que perdonan errores", "primer_modelo": "Escuadrón de 10 Guardias: piezas simples, perfecto para aprender pincel seco"},
      "presupuesto": {"min": 40, "max": 160, "moneda": "€", "consejos": ["La facción más barata en segunda mano por volumen", "Los tanques de plástico antiguo se encuentran a precio de ganga"]}
    }
  },
  {
    "slug": "adeptus-mechanicus", "nombre": "Adeptus Mechanicus", "lema": "«La carne es débil; el hierro es paciente»",
    "universo": "40k", "grupo": "Imperium",
    "lore": "El Adeptus Mechanicus custodia todo el conocimiento técnico que le queda a la humanidad desde sus mundos forja rojos. Sus sacerdotes ingenieros no reparan máquinas: las veneran, las ungen y les rezan al Dios Máquina. Sus ejércitos marchan entre hileras de skitarii aumentados y armas que nadie más entiende. El Imperio los necesita para todo; ellos, al Imperio, cada vez menos.",
    "estilo_juego": "Disparo especializado y sinergias tecnológicas: cada unidad cumple una función concreta que se encadena.",
    "tono": ["misterioso", "tecnológico", "ritual"],
    "tags_quiz": ["orden", "disparo", "tecnológico", "sombrío", "tramas"],
    "dificultad": "principiante",
    "color": {"accent": "#c14a3a", "accent2": "#3ddbb8", "gradiente": "linear-gradient(160deg,#180a08,#c14a3a)"},
    "relacionadas": ["astra-militarum", "necrones", "imperial-knights"],
    "subfacciones": [],
    "empezar": {
      "libros": ["Mechanicum — Graham McNeill (Herejía de Horus)", "Antologías del Adeptus Mechanicus (Black Library)"],
      "producto": "Combat Patrol: Adeptus Mechanicus (~135 €)",
      "videojuegos": ["Warhammer 40,000: Mechanicus (estrategia por turnos, juegas con ellos)", "Tacticus (gratuito)"],
      "media": ["Warhammer+: lore de los mundos forja"],
      "pintura": {"esquema": "Túnica roja con lavatura oscura + metalizado en cibermiembros; verde energía en armas", "primer_modelo": "Rangers Skitarii: túnicas lisas, ideales para empezar sin miedo"},
      "presupuesto": {"min": 45, "max": 150, "moneda": "€", "consejos": ["Muchas minis pequeñas = ejército pintado rápido", "El videojuego Mechanicus es la mejor puerta de entrada al lore"]}
    }
  },
  {
    "slug": "imperial-knights", "nombre": "Caballeros Imperiales", "lema": "«El honor es la única armadura que no se rompe»",
    "universo": "40k", "grupo": "Imperium",
    "lore": "Casas nobles que conservan los últimos tronos de guerra de la Edad de la Tecnología: máquinas colosales pilotadas por linajes que juran lealtad a su mundo y a sus alianzas. Un Caballero Imperial puede decidir una batalla él solo; una lanza completa puede ganar una guerra. Sus casas se rigen por honor feudal, deudas antiguas y juramentos que pesan más que la propia vida.",
    "estilo_juego": "Ejército de 3 a 5 máquinas gigantes: pocas decisiones, mucho impacto. Ideal para partidas rápidas.",
    "tono": ["majestuoso", "feudal"],
    "tags_quiz": ["orden", "élite", "aguante", "caro", "poco_tiempo"],
    "dificultad": "medio",
    "color": {"accent": "#b08d57", "accent2": "#4a3c28", "gradiente": "linear-gradient(160deg,#161006,#b08d57)"},
    "relacionadas": ["astra-militarum", "adeptus-mechanicus", "chaos-knights"],
    "subfacciones": [],
    "empezar": {
      "libros": ["Relatos de las Casas en antologías de la Era Indomitus (Black Library)"],
      "producto": "Caja de 1 Caballero (~45-55 €); con 3 tienes ejército completo",
      "videojuegos": ["Battlesector (apariciones)", "Tacticus (gratuito)"],
      "media": ["Warhammer+: lore de las Casas juradas"],
      "pintura": {"esquema": "Blanco hueso o gris con heráldica de tu Casa; escudos y estandartes para lucirte", "primer_modelo": "Un Caballero Armiger: más pequeño y rápido de pintar que los grandes"},
      "presupuesto": {"min": 50, "max": 180, "moneda": "€", "consejos": ["Pocas minis grandes = pocas horas de montaje, presupuesto alto por pieza", "Perfecto si quieres jugar en una hora y pintar sin prisa"]}
    }
  },
  {
    "slug": "grey-knights", "nombre": "Grey Knights", "lema": "«Nadie permanece inocente»",
    "universo": "40k", "grupo": "Imperium",
    "lore": "El último secreto del Imperio: un capítulo entero de psíquicos entrenados para una sola guerra, la de los demonios. Cada Grey Knight es un cazador de lo imposible, armado con armadura bendecida y hojas de fuerza. Sus victorias casi nunca se recuerdan, porque el precio de que el mundo sepa de los demonios suele ser la purga de quienes lo supieron.",
    "estilo_juego": "Élite psíquica pequeña y versátil: teleportación, protecciones y fuego bendito contra lo imposible.",
    "tono": ["sombrío", "místico"],
    "tags_quiz": ["orden", "élite", "melé", "magia", "sombrío"],
    "dificultad": "avanzado",
    "color": {"accent": "#aab7c4", "accent2": "#4a6785", "gradiente": "linear-gradient(160deg,#0d1218,#aab7c4)"},
    "relacionadas": ["space-marines", "chaos-daemons", "inquisicion"],
    "subfacciones": [],
    "empezar": {
      "libros": ["Malleus — Ian Watson"],
      "producto": "Combat Patrol: Grey Knights (~135 €)",
      "videojuegos": ["Warhammer 40,000: Chaos Gate - Daemonhunters (eres un escuadrón de Grey Knights)"],
      "media": ["Warhammer+: historias de la Hermandad"],
      "pintura": {"esquema": "Gris plateado con lavatura azulada, pergamino en hombreras y sellos rojos de pureza", "primer_modelo": "Escuadra de Strike Squad: 5 marines plateados, esquema sencillo y elegante"},
      "presupuesto": {"min": 50, "max": 150, "moneda": "€", "consejos": ["Ejército pequeño y temático, rejugable durante años", "Chaos Gate - Daemonhunters es la mejor forma de enamorarte de ellos"]}
    }
  },
  {
    "slug": "deathwatch", "nombre": "Deathwatch", "lema": "«La vigilia no termina jamás»",
    "universo": "40k", "grupo": "Imperium",
    "lore": "Cuando una amenaza xenos es demasiado grave para un solo capítulo, la Deathwatch responde. Marines Espaciales veteranos de cien capítulos distintos sirven juntos en fortalezas vigilantes, cazando alienígenas en equipos pequeños y letales. Es un deber duro y temporal: cada hermano lleva el emblema de su capítulo en el hombro derecho y la Deathwatch en el izquierdo… hasta que su vigilia termina.",
    "estilo_juego": "Escuadras pequeñas de especialistas: munición especial, flexibilidad total. También es la base del juego Kill Team.",
    "tono": ["sombrío", "frontera"],
    "tags_quiz": ["orden", "élite", "poco_tiempo", "melé", "disparo"],
    "dificultad": "medio",
    "color": {"accent": "#8e9aa7", "accent2": "#2b2b2b", "gradiente": "linear-gradient(160deg,#0d0f12,#8e9aa7)"},
    "relacionadas": ["space-marines", "inquisicion", "genestealer-cults"],
    "subfacciones": [],
    "empezar": {
      "libros": ["Trilogía The Outer Dark — Guy Haley", "Antologías Deathwatch (Black Library)"],
      "producto": "Combat Patrol: Deathwatch (~135 €) o equipo Kill Team de Deathwatch (más barato)",
      "videojuegos": ["Kill Team (modo de juego de mesa)", "Tacticus (gratuito)"],
      "media": ["Warhammer+: misiones de la Deathwatch"],
      "pintura": {"esquema": "Negro y plata con el hombro derecho del color de tu capítulo favorito", "primer_modelo": "Escuadra Kill Team: 5-7 minis, cada una con rol distinto"},
      "presupuesto": {"min": 45, "max": 140, "moneda": "€", "consejos": ["Vía Kill Team es de las entradas más económicas al hobby", "Permite mezclar esquemas de varios capítulos: muy personalizable"]}
    }
  },
  {
    "slug": "inquisicion", "nombre": "Inquisición / Agents of the Imperium", "lema": "«No hay inocentes, solo grados de culpa»",
    "universo": "40k", "grupo": "Imperium",
    "lore": "La Inquisición no es un ejército: es una licencia para hacer lo que haga falta. Inquisidores con autoridad ilimitada persiguen herejía, mutación y xenos, acompañados de los séquitos más variados: hermanas, marines, asesinos, sabios y cosas peores. No hay dos iguales: la única regla es proteger al Imperio, cueste lo que cueste. Cuesta casi siempre más de lo que imaginas.",
    "estilo_juego": "Ejército personalizado: eliges agentes de otras facciones y los unes bajo tu Inquisidor. Máxima libertad, reglas de lista algo más complejas.",
    "tono": ["sombrío", "conspirativo"],
    "tags_quiz": ["orden", "tramas", "sombrío", "élite"],
    "dificultad": "avanzado",
    "color": {"accent": "#9c6b9e", "accent2": "#c8a24a", "gradiente": "linear-gradient(160deg,#14091a,#9c6b9e)"},
    "relacionadas": ["adepta-sororitas", "grey-knights", "deathwatch"],
    "subfacciones": [],
    "empezar": {
      "libros": ["Trilogía Eisenhorn: Xenos, Malleus, Hereticus — Dan Abnett"],
      "producto": "Caja Agents of the Imperium (~40 €) + fichas de agentes; ideal como ejército pequeño o aliado",
      "videojuegos": ["Warhammer 40,000: Rogue Trader (los inquisidores mandan de verdad)", "Darktide"],
      "media": ["Warhammer+: los ordos de la Inquisición", "Rogue Trader es la mejor introducción jugable al lore"],
      "pintura": {"esquema": "Negro, púrpura y dorado con símbolos del ordo que elijas", "primer_modelo": "El Inquisidor de la caja Agents: una sola mini detallada para empezar con calma"},
      "presupuesto": {"min": 40, "max": 120, "moneda": "€", "consejos": ["La entrada más barata posible si quieres jugar con pocas minis", "Requiere leer un poco más de reglas: para quien ya haya jugado algo"]}
    }
  },
  # ============ CAOS ============
  {
    "slug": "chaos-space-marines", "nombre": "Chaos Space Marines", "lema": "«El Imperio arderá, y nosotros encenderemos la mecha»",
    "universo": "40k", "grupo": "Caos",
    "lore": "Hace diez mil años, la mitad de las Legiones del Emperador se volvió contra él. Los que sobrevivieron quedaron atrapados en el Ojo del Terror, donde el tiempo se retuerce y las promesas del Caos se cumplen a medias. Hoy son bandas de guerra que saquean, conspiran y luchan entre sí, buscando el favor de los Dioses Oscuros y una venganza que ni la eternidad ha enfriado.",
    "estilo_juego": "Como los Marines leales pero más sucio: estratagemas de traición, marcas de los dioses y unidades que castigan los errores rivales.",
    "tono": ["sombrío", "trágico", "corrupto"],
    "tags_quiz": ["caos", "melé", "disparo", "sombrío", "trágico"],
    "dificultad": "medio",
    "color": {"accent": "#7a2f2f", "accent2": "#4a1f5e", "gradiente": "linear-gradient(160deg,#12060a,#7a2f2f)"},
    "relacionadas": ["space-marines", "death-guard", "thousand-sons", "world-eaters", "emperors-children", "chaos-daemons"],
    "subfacciones": ["word-bearers", "night-lords", "iron-warriors", "alpha-legion"],
    "empezar": {
      "libros": ["Talon of Horus — Aaron Dembski-Bowden", "The First Heretic — Aaron Dembski-Bowden (Word Bearers)"],
      "producto": "Combat Patrol: Chaos Space Marines (~135 €)",
      "videojuegos": ["Space Marine 2 (los combates)", "Battlesector"],
      "media": ["Warhammer+: las Legiones Traidoras una a una"],
      "pintura": {"esquema": "Base oscura (negro o azul noche) con bordes oxidados, iconos del Caos y luces frías", "primer_modelo": "Escuadra de Legionarios del Caos: 5-10 minis versátiles"},
      "presupuesto": {"min": 45, "max": 160, "moneda": "€", "consejos": ["Mucha segunda mano disponible", "Puedes mezclar bandas de distintas legiones sin problema"]}
    }
  },
  {
    "slug": "death-guard", "nombre": "Death Guard", "lema": "«La plaga es paciente»",
    "universo": "40k", "grupo": "Caos",
    "lore": "La Séptima Legión siguió a Mortarion en su traición y pagó el precio: atrapada en la Disformidad, se entregó a Nurgle para sobrevivir. Ahora marchan hinchados de plaga, sin sentir dolor ni miedo, sembrando enfermedades que consumen mundos enteros. No corren: avanzan. Nada los detiene, porque nada puede morir dos veces.",
    "estilo_juego": "El ejército más duro del juego a corta distancia: ignora daño, contagia penalizaciones y gana por puro desgaste.",
    "tono": ["sombrío", "podrido", "imparable"],
    "tags_quiz": ["caos", "aguante", "sombrío", "horda", "melé"],
    "dificultad": "principiante",
    "color": {"accent": "#8a9a5b", "accent2": "#4a5e3a", "gradiente": "linear-gradient(160deg,#12160a,#8a9a5b)"},
    "relacionadas": ["chaos-space-marines", "chaos-daemons"],
    "subfacciones": [],
    "empezar": {
      "libros": ["Mortarion: The Pale King — David Guymer", "Sagas de la Herejía donde la Séptima tiene peso"],
      "producto": "Combat Patrol: Death Guard (~135 €)",
      "videojuegos": ["Space Marine 2 (enemigos)", "Chaos Gate - Daemonhunters (enemigos)"],
      "media": ["Warhammer+: el Jardín de Nurgle"],
      "pintura": {"esquema": "Verde pálido con lavatura marrón, óxidos naranjas y moho; muy agradecido con el pincel seco", "primer_modelo": "Escuadra de Plague Marines: bultos y texturas que perdonan cualquier error"},
      "presupuesto": {"min": 45, "max": 155, "moneda": "€", "consejos": ["El esquema 'sucio' es el más fácil de pintar de todo el hobby", "Estilo lento y duro: perfecto para novatos tácticos"]}
    }
  },
  {
    "slug": "thousand-sons", "nombre": "Thousand Sons", "lema": "«El conocimiento es poder; custódialo bien»",
    "universo": "40k", "grupo": "Caos",
    "lore": "Los Hijos de Magnus buscaban el conocimiento por encima de todo, y el conocimiento los buscó a ellos. Tras su caída, una maldición los consumía; se salvaron encerrando sus almas en armaduras de rubí. Ahora son hechiceros inmortales al servicio de Tzeentch, tejiendo destinos ajenos mientras su legión sigue creciendo… a costa de lo que fueron.",
    "estilo_juego": "Magia y disparo psíquico: hechizos que doblan la partida y marines de rubí muy resistentes. Poca tropa, mucha calidad.",
    "tono": ["místico", "majestuoso", "trágico"],
    "tags_quiz": ["caos", "magia", "disparo", "majestuoso", "élite"],
    "dificultad": "medio",
    "color": {"accent": "#2f5fae", "accent2": "#c8a24a", "gradiente": "linear-gradient(160deg,#080d1c,#2f5fae)"},
    "relacionadas": ["chaos-space-marines", "chaos-daemons"],
    "subfacciones": [],
    "empezar": {
      "libros": ["A Thousand Sons — Graham McNeill (Herejía de Horus)"],
      "producto": "Combat Patrol: Thousand Sons (~135 €)",
      "videojuegos": ["Chaos Gate - Daemonhunters (enemigos)", "Tacticus (gratuito)"],
      "media": ["Warhammer+: Magnus y la caída de Próspero"],
      "pintura": {"esquema": "Azul profundo con dorado en bordes y rubíes; glifos sencillos con pincel fino", "primer_modelo": "Rubric Marines: armaduras lisas y simétricas, fáciles de pintar bien"},
      "presupuesto": {"min": 50, "max": 160, "moneda": "€", "consejos": ["Ejército pequeño y vistoso", "Si te gusta la magia y controlar la partida, no hay nada igual"]}
    }
  },
  {
    "slug": "world-eaters", "nombre": "World Eaters", "lema": "«Sangre para el Dios de la Sangre»",
    "universo": "40k", "grupo": "Caos",
    "lore": "Los Devoradores de Mundos de Angron nunca quisieron ser nada más que furia. Los Clavos del Carnicero que llevan en el cráneo les niegan cualquier emoción que no sea la ira, y su único dios, Khorne, les pide cabezas. No hay plan, ni tregua, ni botín: hay una marea roja que carga gritando hasta que no queda nada que matar… y entonces siguen gritando.",
    "estilo_juego": "Carga frontal constante: bonificadores por cargar, unidades que mueren matando y cero paciencia. El ejército más fácil de entender.",
    "tono": ["salvaje", "violento"],
    "tags_quiz": ["caos", "melé", "salvaje", "horda"],
    "dificultad": "principiante",
    "color": {"accent": "#d0422f", "accent2": "#c8a24a", "gradiente": "linear-gradient(160deg,#180605,#d0422f)"},
    "relacionadas": ["chaos-space-marines", "chaos-daemons"],
    "subfacciones": [],
    "empezar": {
      "libros": ["Betrayer — Chris Wraight (Herejía de Horus, centrada en Angron)"],
      "producto": "Combat Patrol: World Eaters (~135 €)",
      "videojuegos": ["Space Marine 2 (enemigos)", "Tacticus (gratuito)"],
      "media": ["Warhammer+: los Doce Devoradores"],
      "pintura": {"esquema": "Rojo sangre con latón y cráneos; lavaturas rojizas y sangre técnica que se aplica sola", "primer_modelo": "Escuadra de Khorne Berzerkers: miniaturas dinámicas y resultado rápido"},
      "presupuesto": {"min": 45, "max": 150, "moneda": "€", "consejos": ["Reglas simples = curva de aprendizaje corta", "La pintura de sangre perdona muchísimo"]}
    }
  },
  {
    "slug": "emperors-children", "nombre": "Emperor's Children", "lema": "«La perfección exige sacrificio; el tuyo»",
    "universo": "40k", "grupo": "Caos",
    "lore": "La Tercera Legión buscaba la perfección en todo: en el arte, en la guerra, en la sensación. Esa búsqueda los llevó a Slaanesh, y su caída fue la más sonora. Hoy son los Hijos del Ruido: guerreros que convierten la batalla en un concierto de gritos, colores imposibles y armas que chillan. Para ellos, el horror es solo estética que aún no has aprendido a apreciar.",
    "estilo_juego": "Velocidad y duelo: unidades rápidas que buscan el combate perfecto, con ruido que desordena al rival.",
    "tono": ["excesivo", "estético", "inquietante"],
    "tags_quiz": ["caos", "melé", "rápido", "majestuoso", "tramas"],
    "dificultad": "medio",
    "color": {"accent": "#b565c7", "accent2": "#c8a24a", "gradiente": "linear-gradient(160deg,#160a1c,#b565c7)"},
    "relacionadas": ["chaos-space-marines", "chaos-daemons"],
    "subfacciones": [],
    "empezar": {
      "libros": ["Fulgrim — Graham McNeill (Herejía de Horus)"],
      "producto": "Combat Patrol: Emperor's Children (~135 €)",
      "videojuegos": ["Space Marine 2 (enemigos)", "Tacticus (gratuito)"],
      "media": ["Warhammer+: la caída de Fulgrim"],
      "pintura": {"esquema": "Púrpura y rosa con dorado; la facción con más libertad cromática del hobby", "primer_modelo": "Noise Marines: pocas piezas y mucho color"},
      "presupuesto": {"min": 45, "max": 150, "moneda": "€", "consejos": ["Ideal si quieres pintar algo distinto a todo lo demás", "Estilo de juego rápido para quien no quiere partidas largas"]}
    }
  },
  {
    "slug": "chaos-daemons", "nombre": "Chaos Daemons", "lema": "«Los Dioses Oscuros siempre cobran»",
    "universo": "40k", "grupo": "Caos",
    "lore": "Cuando la Disformidad se derrama sobre la realidad, llegan ellos: legiones de demonios que son a la vez soldados, armas y hambre. Cada dios lanza a los suyos: sangrientos de Khorne, portadores de plaga de Nurgle, horrores cambiantes de Tzeentch y tentaciones de Slaanesh. No necesitan logística ni moral: solo una grieta por la que entrar y un mundo que devorar.",
    "estilo_juego": "Hordas temáticas por dios: cada una juega completamente distinto. Mucha minitura por caja, precio amable.",
    "tono": ["horror", "fantástico"],
    "tags_quiz": ["caos", "magia", "melé", "sombrío", "horda"],
    "dificultad": "medio",
    "color": {"accent": "#c04a4a", "accent2": "#4a1f5e", "gradiente": "linear-gradient(160deg,#140608,#c04a4a)"},
    "relacionadas": ["chaos-space-marines", "death-guard", "thousand-sons", "world-eaters", "emperors-children"],
    "subfacciones": [],
    "empezar": {
      "libros": ["Antologías de los Dioses Oscuros (Black Library)", "La trilogía Eisenhorn (apariciones memorables)"],
      "producto": "Combat Patrol: Daemons (~135 €); una misma caja sirve para los cuatro dioses",
      "videojuegos": ["Chaos Gate - Daemonhunters (los combates)", "Tacticus (gratuito)"],
      "media": ["Warhammer+: cada dios tiene su serie de lore"],
      "pintura": {"esquema": "Elige un dios y su paleta: rojo/latón, verde podrido, azul imposible o rosa/dorado", "primer_modelo": "Bloodletters: 10 minis de una pieza, se pintan en una tarde"},
      "presupuesto": {"min": 40, "max": 150, "moneda": "€", "consejos": ["Las cajas traen muchísimas minis por euro", "Puedes empezar por un solo dios y ampliar después"]}
    }
  },
  {
    "slug": "chaos-knights", "nombre": "Chaos Knights", "lema": "«Nuestros juramentos murieron; nuestro hambre, no»",
    "universo": "40k", "grupo": "Caos",
    "lore": "Donde una Casa jurada al Imperio se rompe, nace una Casa Traidora. Tronos de guerra corrompidos por pactos oscuros, pilotados por linajes que cambiaron el honor por poder. Un Caballero del Caos es una fortaleza andante envuelta en iconos impíos: la misma nobleza que los Imperiales, podrida hasta el último engranaje.",
    "estilo_juego": "Igual que los Caballeros Imperiales pero con marcas del Caos: máquinas gigantes que corrompen lo que tocan.",
    "tono": ["corrupto", "feudal"],
    "tags_quiz": ["caos", "élite", "aguante", "caro"],
    "dificultad": "avanzado",
    "color": {"accent": "#7d3b3b", "accent2": "#2b2b2b", "gradiente": "linear-gradient(160deg,#120808,#7d3b3b)"},
    "relacionadas": ["imperial-knights", "chaos-space-marines"],
    "subfacciones": [],
    "empezar": {
      "libros": ["Relatos de Casas Traidoras en la Herejía de Horus (Black Library)"],
      "producto": "Caja de 1 Caballero del Caos (~45-55 €)",
      "videojuegos": ["Apariciones menores en juegos de la Era Indomitus; lore en Warhammer+"],
      "media": ["Warhammer+: las Casas Traidoras"],
      "pintura": {"esquema": "Metal oscuro con óxidos, iconos caóticos y veladuras rojizas", "primer_modelo": "Un Caballero Despojo (Despoiler): una sola mini grande y espectacular"},
      "presupuesto": {"min": 50, "max": 170, "moneda": "€", "consejos": ["Mismo perfil que Caballeros Imperiales con estética del Caos", "Elige por el corazón, no por las reglas"]}
    }
  },
  # ============ XENOS ============
  {
    "slug": "orkos", "nombre": "Orkos", "lema": "«¡WAAAGH!»",
    "universo": "40k", "grupo": "Xenos",
    "lore": "Los orkos no necesitan motivo para luchar: pelear es el motivo. Son una marea verde de músculo, chatarra y fe en sí misma que cree con tanta fuerza en sus cachivaches que a veces funcionan. Cuanto más ganan, más crecen… literalmente. No tienen plan de conquista; tienen una WAAAGH!, y eso es más que suficiente. Si no existieran, el Imperio habría tenido que inventarlos como excusa.",
    "estilo_juego": "Horda barata y resistente: muchísimas minis, cuerpo a cuerpo caótico y vehículos que explotan tan a menudo como disparan.",
    "tono": ["salvaje", "humorístico"],
    "tags_quiz": ["destrucción", "salvaje", "humor", "horda", "melé", "barato", "pintura_fácil"],
    "dificultad": "principiante",
    "color": {"accent": "#5f8a3d", "accent2": "#c8a24a", "gradiente": "linear-gradient(160deg,#0d1408,#5f8a3d)"},
    "relacionadas": ["tiranidos", "astra-militarum", "genestealer-cults"],
    "subfacciones": [],
    "empezar": {
      "libros": ["Warboss — Guy Haley"],
      "producto": "Combat Patrol: Orks (~135 €); de las cajas con más minis por euro",
      "videojuegos": ["Shootas, Blood & Teef! (plataformas 2D, pura comedia orka)", "Dawn of War", "Tacticus (gratuito)"],
      "media": ["Warhammer+: la WAAAGH! explicada"],
      "pintura": {"esquema": "Verde piel con lavatura marrón, ropa roja y metal oxidado; nada puede salir mal", "primer_modelo": "Escuadra de 10-20 Boyz: minis de una o dos piezas"},
      "presupuesto": {"min": 40, "max": 150, "moneda": "€", "consejos": ["La facción más divertida para pintar con hijos o amigos", "Segunda mano muy abundante y barata"]}
    }
  },
  {
    "slug": "aeldari", "nombre": "Aeldari (Craftworlds)", "lema": "«Caminamos el filo entre la ruina y la esperanza»",
    "universo": "40k", "grupo": "Xenos",
    "lore": "Una especie antigua que gobernó la galaxia y casi se exterminó a sí misma por aburrimiento. Hoy son los supervivientes: refugiados en ciudades-nave llamadas Mundos Astronave, siguiendo el Camino para no caer en los excesos que destruyeron a su pueblo. Frágiles en número, perfectos en combate: cada Aeldari vale más que un ejército humano, y cada muerte es una catástrofe que recuerdan durante siglos.",
    "estilo_juego": "Movimiento y precisión: ejércitos rápidos y frágiles que ganan posicionando mejor que el rival. Curva de aprendizaje alta, techo muy alto.",
    "tono": ["elegante", "trágico", "místico"],
    "tags_quiz": ["xenos", "rápido", "disparo", "tramas", "majestuoso", "trágico"],
    "dificultad": "avanzado",
    "color": {"accent": "#7a4bb8", "accent2": "#c8a24a", "gradiente": "linear-gradient(160deg,#0d0818,#7a4bb8)"},
    "relacionadas": ["drukhari", "harlequins", "ynnari"],
    "subfacciones": ["ulthwe", "iyanden", "biel-tan", "alaitoc", "saim-hann"],
    "empezar": {
      "libros": ["Path of the Warrior — Gav Thorpe (inicio de la trilogía del Camino)"],
      "producto": "Combat Patrol: Aeldari (~135 €)",
      "videojuegos": ["Dawn of War", "Battlesector", "Gladius"],
      "media": ["Warhammer+: los Mundos Astronave uno a uno"],
      "pintura": {"esquema": "Blanco o gris claro con el color de tu Mundo Astronave en capas y yelmos", "primer_modelo": "Guardianes Defensores: 10 minis rápidas de montar"},
      "presupuesto": {"min": 45, "max": 160, "moneda": "€", "consejos": ["Facción exigente: mejor si ya has visto alguna partida", "Los esquemas claros lucen muchísimo"]}
    }
  },
  {
    "slug": "drukhari", "nombre": "Drukhari", "lema": "«El dolor es un arte; sé nuestro lienzo»",
    "universo": "40k", "grupo": "Xenos",
    "lore": "Los Oscuros rechazaron el Camino y se quedaron con la parte del imperio Aeldari que no quería límites. Desde Commorragh, la ciudad de los mil portales, lanzan incursiones para capturar esclavos: su sociedad necesita el sufrimiento ajeno para mantenerse viva. Son elegantes, crueles hasta lo artístico, y rápidos: si ves llegar a los Drukhari, ya es demasiado tarde para casi todo.",
    "estilo_juego": "Velocidad extrema y pegada de primer turno: ganan o mueren rápido. Nada de resistir: correr, golpear, desaparecer.",
    "tono": ["oscuro", "elegante", "cruel"],
    "tags_quiz": ["xenos", "rápido", "melé", "sombrío", "tramas"],
    "dificultad": "avanzado",
    "color": {"accent": "#4f2f6b", "accent2": "#3ddbb8", "gradiente": "linear-gradient(160deg,#0c0614,#4f2f6b)"},
    "relacionadas": ["aeldari", "harlequins", "ynnari"],
    "subfacciones": [],
    "empezar": {
      "libros": ["Path of the Dark Eldar — Gav Thorpe"],
      "producto": "Combat Patrol: Drukhari (~135 €)",
      "videojuegos": ["Battlesector", "Tacticus (gratuito)"],
      "media": ["Warhammer+: Commorragh y sus cónclaves"],
      "pintura": {"esquema": "Morados fríos con detalles en verde tóxico o turquesa; minis esbeltas y agradecidas", "primer_modelo": "Guerreros de Cábala: 10 minis finas con esquema sencillo"},
      "presupuesto": {"min": 45, "max": 155, "moneda": "€", "consejos": ["Estética inconfundible: o te enamora o no es la tuya", "Juego agresivo para quien odia esperar"]}
    }
  },
  {
    "slug": "harlequins", "nombre": "Harlequins", "lema": "«La última función siempre es la mejor»",
    "universo": "40k", "grupo": "Xenos",
    "lore": "Los Arlequines son la orden más antigua de los Aeldari: guerreros-acróbatas que sirven al Dios que Ríe y custodian los Portales de la Telaraña. En batalla parecen una danza imposible de máscaras y cuchillas; fuera de ella, son mensajeros, espías y heraldos de profecías que nadie más entiende. Ni siquiera los demás Aeldari saben del todo en qué bando juegan.",
    "estilo_juego": "Movimiento imposible: unidades que bailan entre disparos y llegan al cuerpo a cuerpo casi intactas. Ejército diminuto y caro por mini.",
    "tono": ["teatral", "místico"],
    "tags_quiz": ["xenos", "rápido", "melé", "magia", "majestuoso"],
    "dificultad": "avanzado",
    "color": {"accent": "#d9d9d9", "accent2": "#7a4bb8", "gradiente": "linear-gradient(160deg,#101014,#d9d9d9)"},
    "relacionadas": ["aeldari", "drukhari", "ynnari"],
    "subfacciones": [],
    "empezar": {
      "libros": ["Antologías de la Telaraña (Black Library)"],
      "producto": "Caja de Troupe de Harlequines (~35-45 €); con 2-3 cajas tienes ejército",
      "videojuegos": ["Pocas apariciones jugables; lore en Warhammer+"],
      "media": ["Warhammer+: el Dios que Ríe"],
      "pintura": {"esquema": "Patrón de rombos en blanco y negro con máscara de color libre; cada mini puede ser única", "primer_modelo": "Troupe de 5: pocas minis, máxima personalidad"},
      "presupuesto": {"min": 40, "max": 130, "moneda": "€", "consejos": ["El ejército más pequeño del juego: ideal para pintar poco y jugar mucho", "Reglas complejas: para quien ya domine lo básico"]}
    }
  },
  {
    "slug": "ynnari", "nombre": "Ynnari", "lema": "«Que despierte el Dios de los Muertos»",
    "universo": "40k", "grupo": "Xenos",
    "lore": "Los emisarios de Ynnead, el dios Aeldari que está despertando del reino de los muertos. Reclutan almas de todas las sendas —Mundos Astronave, Oscuros, Arlequines— para un único objetivo: que su dios nazca y devore a Quien Tiene Sed. Son una facción joven, incómoda para todos y necesaria para muchos: la esperanza Aeldari tiene forma de lanza y de funeral.",
    "estilo_juego": "Mezcla de unidades Aeldari y Drukhari con reglas propias de resurrección: flexible y temático.",
    "tono": ["místico", "esperanzador", "fúnebre"],
    "tags_quiz": ["xenos", "magia", "rápido", "trágico"],
    "dificultad": "avanzado",
    "color": {"accent": "#9fb0c8", "accent2": "#4f2f6b", "gradiente": "linear-gradient(160deg,#0c1016,#9fb0c8)"},
    "relacionadas": ["aeldari", "drukhari", "harlequins"],
    "subfacciones": [],
    "empezar": {
      "libros": ["La trilogía del Camino (volumen final) — Gav Thorpe"],
      "producto": "No tiene caja propia: se construye con cajas de Aeldari y Drukhari",
      "videojuegos": ["Pocas apariciones directas; lore en Warhammer+ y vídeos de comunidad"],
      "media": ["Warhammer+: Ynnead y sus emisarios"],
      "pintura": {"esquema": "Gris hueso con gris azulado y detalles espectrales", "primer_modelo": "Una caja de Aeldari pintada en la paleta Ynnari"},
      "presupuesto": {"min": 45, "max": 150, "moneda": "€", "consejos": ["Para fans del lore Aeldari que quieren su propio giro", "Requiere leer reglas de varias fuentes"]}
    }
  },
  {
    "slug": "necrones", "nombre": "Necrones", "lema": "«Los cuerpos mueren. El metal es eterno»",
    "universo": "40k", "grupo": "Xenos",
    "lore": "Los amos originales de la galaxia despertaron de un sueño de sesenta millones de años y encontraron la casa ocupada. Los Necrones no conquistan: reclaman. Sus cuerpos metálicos se reparan solos, sus armas deshacen la materia y su paciencia es geológica. Cada mundo tumba que se abre es un reino más que vuelve a manos de sus dueños… y cada dinastía despierta con sus propios rencores.",
    "estilo_juego": "Avance implacable: unidades duras que ignoran moral, se regeneran y disparan armas que ignoran armaduras. Lento y difícil de matar.",
    "tono": ["imparable", "antiguo", "frío"],
    "tags_quiz": ["xenos", "aguante", "disparo", "sombrío", "tecnológico", "pintura_fácil"],
    "dificultad": "principiante",
    "color": {"accent": "#3ddbb8", "accent2": "#0e6f5c", "gradiente": "linear-gradient(160deg,#041f1a,#0e6f5c)"},
    "relacionadas": ["tiranidos", "adeptus-mechanicus", "astra-militarum"],
    "subfacciones": ["szarekhan", "nihilakh", "novokh", "mephrit", "sautekh"],
    "empezar": {
      "libros": ["Lords of Silence — Chris Wraight (Herejía de Horus)", "Antologías de los mundos tumba (Black Library)"],
      "producto": "Combat Patrol: Necrons (~135 €) o la caja Leviatán si quieres rival incluido",
      "videojuegos": ["Warhammer 40,000: Mechanicus (son los enemigos)", "Battlesector", "Tacticus (gratuito)"],
      "media": ["Warhammer+: las dinastías y los C'tan"],
      "pintura": {"esquema": "Metal plateado con lavatura negra + verde energía en armas y ojos", "primer_modelo": "5 Guerreros Necrones: pocas piezas, perfectas para practicar metalizados"},
      "presupuesto": {"min": 45, "max": 140, "moneda": "€", "consejos": ["Esquema metálico = el más fácil de pintar junto con la plaga", "Estilo lento y duro: ideal para novatos"]}
    }
  },
  {
    "slug": "tau-empire", "nombre": "T'au Empire", "lema": "«Por el Bien Supremo»",
    "universo": "40k", "grupo": "Xenos",
    "lore": "Una especie joven que descubrió el viaje espacial hace seis mil años y casi se destruye a sí misma antes de unirse bajo el Bien Supremo. Los T'au no entienden el Imperio, ni su crueldad, ni su miedo al progreso: ofrecen a las demás razas un lugar en su imperio… o su artillería, si rechazan la oferta. Sus armaduras de combate y sus drones son los mejores aliados que puede tener quien acepte.",
    "estilo_juego": "Disparo a larga distancia puro: armaduras de crisis, drones y tanques que borran al rival antes de que llegue. Casi nada de cuerpo a cuerpo.",
    "tono": ["tecnológico", "optimista", "disciplinado"],
    "tags_quiz": ["xenos", "disparo", "tecnológico", "héroe"],
    "dificultad": "principiante",
    "color": {"accent": "#3f7fbf", "accent2": "#d9d9d9", "gradiente": "linear-gradient(160deg,#081018,#3f7fbf)"},
    "relacionadas": ["astra-militarum", "genestealer-cults", "orkos"],
    "subfacciones": ["tau-sept", "viorla", "dalyth", "borkan", "farsight-enclaves"],
    "empezar": {
      "libros": ["Farsight: Crisis of Faith — Josh Reynolds"],
      "producto": "Combat Patrol: T'au Empire (~135 €)",
      "videojuegos": ["Dawn of War (facción jugable)", "Gladius", "Tacticus (gratuito)"],
      "media": ["Warhammer+: los septos y la expansión t'au"],
      "pintura": {"esquema": "Azul claro con blanco y detalles del septo; armaduras lisas muy agradecidas", "primer_modelo": "Fire Warriors: 10 minis de piezas grandes y sencillas"},
      "presupuesto": {"min": 45, "max": 160, "moneda": "€", "consejos": ["La facción más 'limpia' de pintar del juego", "Si solo te gusta disparar, esta es tu casa"]}
    }
  },
  {
    "slug": "tiranidos", "nombre": "Tiránidos", "lema": "«El hambre no negocia»",
    "universo": "40k", "grupo": "Xenos",
    "lore": "No son un ejército: son un hambre. Los Tiránidos vienen de fuera de la galaxia, guiados por una Mente Enjambre que solo busca biomasa. Cada mundo que devoran se convierte en materia prima para la siguiente flota. No negocian, no retroceden, no temen. Los esporos llegan antes que las garras, y cuando el cielo se llena de micetos, el planeta ya está muerto aunque aún luche.",
    "estilo_juego": "Enjambre: muchas criaturas baratas que saturan, sinergias de sinapsis y monstruos que se comen lo que pillan.",
    "tono": ["horror", "biológico", "imparable"],
    "tags_quiz": ["xenos", "horda", "melé", "horror", "sombrío"],
    "dificultad": "principiante",
    "color": {"accent": "#8e44ad", "accent2": "#5e2a80", "gradiente": "linear-gradient(160deg,#0e0616,#8e44ad)"},
    "relacionadas": ["genestealer-cults", "orkos", "necrones"],
    "subfacciones": ["leviathan", "behemoth", "kraken"],
    "empezar": {
      "libros": ["The Devastation of Baal — Guy Haley"],
      "producto": "Combat Patrol: Tyranids (~135 €) o la caja Leviatán (la puerta de entrada oficial al hobby)",
      "videojuegos": ["Battlesector", "Space Marine 2 (son el enemigo)"],
      "media": ["Warhammer+: las flotas enjambre"],
      "pintura": {"esquema": "Caparazón morado o rojo con quitina hueso; se pintan rápido con lavaturas", "primer_modelo": "Escuadra de 3-6 Guerreros Tiránidos: el esqueleto de cualquier enjambre"},
      "presupuesto": {"min": 45, "max": 170, "moneda": "€", "consejos": ["La caja Leviatán es el mejor producto de inicio del hobby actual", "Horda = muchas minis: compra con cabeza"]}
    }
  },
  {
    "slug": "genestealer-cults", "nombre": "Genestealer Cults", "lema": "«La estrella hambrienta se acerca»",
    "universo": "40k", "grupo": "Xenos",
    "lore": "Primero llega el abrazo: un beso psíquico que convierte la lealtad en fe. Luego, durante generaciones, el culto crece bajo las minas y las fábricas, paciente y perfectamente organizado. Cuando el mundo está preparado, se alza en revolución con herramientas industriales y rifles robados… y las últimas imágenes que llegan al Imperio son de millones de fieles sonrientes recibiendo a la Flota Enjambre que responde a su llamada.",
    "estilo_juego": "Emboscada y ocultación: unidades que salen de reservas donde menos las esperas. Mucho truco, mucha satisfacción.",
    "tono": ["conspirativo", "horror", "revolucionario"],
    "tags_quiz": ["xenos", "tramas", "aguante", "sombrío", "horror"],
    "dificultad": "medio",
    "color": {"accent": "#8a5aa0", "accent2": "#4a3c28", "gradiente": "linear-gradient(160deg,#100a16,#8a5aa0)"},
    "relacionadas": ["tiranidos", "astra-militarum", "deathwatch"],
    "subfacciones": [],
    "empezar": {
      "libros": ["Antologías de cultos y genestealers (Black Library)"],
      "producto": "Combat Patrol: Genestealer Cults (~135 €)",
      "videojuegos": ["Kill Team (equipos de culto)", "Tacticus (gratuito)"],
      "media": ["Warhammer+: cómo nace un culto"],
      "pintura": {"esquema": "Ropa de faena (grises, caquis) con morado en los infectados", "primer_modelo": "Neófitos híbridos: minis con mucha personalidad y equipo variado"},
      "presupuesto": {"min": 45, "max": 145, "moneda": "€", "consejos": ["Estética única en el hobby: mineros armados hasta los dientes", "Estilo de juego con curva: primero mira una partida"]}
    }
  },
  {
    "slug": "leagues-of-votann", "nombre": "Leagues of Votann", "lema": "«El contrato se cumple»",
    "universo": "40k", "grupo": "Xenos",
    "lore": "Los Kin: descendientes de colonos humanos perdidos, cuidados durante milenios por mentes-ancestro llamadas Votann. Son mineros, comerciantes y artilleros profesionales que operan donde la galaxia es más dura. No les interesa el Imperio ni sus guerras: les interesa el contrato. Y cuando un contrato exige disparar, descubres que la burocracia de los Kin incluye la mejor potencia de fuego del sector.",
    "estilo_juego": "Disparo duro y sinergias de contrato: pocas minis muy armadas que ejecutan un plan sin desviarse.",
    "tono": ["pragmático", "industrial"],
    "tags_quiz": ["xenos", "aguante", "disparo", "tecnológico", "élite"],
    "dificultad": "medio",
    "color": {"accent": "#c8862e", "accent2": "#6b7f3e", "gradiente": "linear-gradient(160deg,#161006,#c8862e)"},
    "relacionadas": ["adeptus-mechanicus", "tau-empire"],
    "subfacciones": [],
    "empezar": {
      "libros": ["Relatos de los Kin en antologías de la Era Indomitus (Black Library)"],
      "producto": "Combat Patrol: Leagues of Votann (~135 €)",
      "videojuegos": ["Tacticus (gratuito, tienen personajes propios)"],
      "media": ["Warhammer+: quiénes son los Kin"],
      "pintura": {"esquema": "Armaduras grises con el color de tu Liga en paneles y barbas", "primer_modelo": "Einhyr Hearthguard: 5 minis contundentes"},
      "presupuesto": {"min": 45, "max": 150, "moneda": "€", "consejos": ["Facción reciente con reglas modernas y equilibradas", "Ejércitos pequeños: menos gasto total"]}
    }
  },

  # ============ SUBFACCIONES 40K ============
  # Capítulos de Marines Espaciales
  {"slug": "ultramarines", "nombre": "Ultramarines", "parent": "space-marines", "lema": "«Valor y honor»",
   "lore": "Los hijos de Guilliman, autores y guardianes del Codex Astartes. Disciplinados, adaptables y el estándar contra el que se mide a todos los demás capítulos.",
   "color": {"accent": "#2e5cb8", "accent2": "#c8a24a"}, "distintivo": "El capítulo del Codex: azul imperial y táctica de manual.",
   "relacionadas": ["imperial-fists", "blood-angels"]},
  {"slug": "blood-angels", "nombre": "Blood Angels", "parent": "space-marines", "lema": "«¡Por Sanguinius y por el Emperador!»",
   "lore": "Herederos de Sanguinius, ángeles de guerra con una maldición: la Sed Roja, una furia heredada de la muerte de su primarca que amenaza con devorarlos en cada batalla.",
   "color": {"accent": "#c0392b", "accent2": "#e6c15c"}, "distintivo": "Belleza y furia: el capítulo más noble y el más temido por lo que esconde.",
   "relacionadas": ["dark-angels", "ultramarines"]},
  {"slug": "dark-angels", "nombre": "Dark Angels", "parent": "space-marines", "lema": "«Arrepiéntete, porque mañana puedes morir»",
   "lore": "La Primera Legión esconde un secreto que arruinaría su nombre: la traición de la mitad de los suyos durante la Herejía. Su cruzada eterna es cazar a los Caídos.",
   "color": {"accent": "#2f6b3a", "accent2": "#aab7c4"}, "distintivo": "Verde monástico, capuchas y secretos. Nada es lo que parece en el Ala del Cuervo.",
   "relacionadas": ["blood-angels", "grey-knights"]},
  {"slug": "space-wolves", "nombre": "Space Wolves", "parent": "space-marines", "lema": "«¡Por Russ y por el Padre de Todos!»",
   "lore": "Los hijos de Leman Russ: vikingos espaciales de Fenris, feroces y ruidosos, que desprecian el Codex y pelean con lobos, hachas y sagas propias.",
   "color": {"accent": "#9fb4c7", "accent2": "#4a6785"}, "distintivo": "Sagas, hidromiel y colmillos: el capítulo que se niega a ser gris.",
   "relacionadas": ["ultramarines", "deathwatch"]},
  {"slug": "salamanders", "nombre": "Salamanders", "parent": "space-marines", "lema": "«Al fuego de la batalla, al yunque de la guerra»",
   "lore": "Los hijos de Vulkan, maestros herreros y el capítulo más humano de todos: protegen a los civiles incluso a costa de sus propias victorias.",
   "color": {"accent": "#3e8e5a", "accent2": "#e6c15c"}, "distintivo": "Verde dragón y llamas: artesanía, fuego y compasión.",
   "relacionadas": ["imperial-fists", "ultramarines"]},
  {"slug": "imperial-fists", "nombre": "Imperial Fists", "parent": "space-marines", "lema": "«Los Puños resistirán»",
   "lore": "Los maestros del asedio y la defensa. Hijos de Rogal Dorn, juraron sostener la línea cuando todos cedieran. Todavía la sostienen.",
   "color": {"accent": "#d9b13b", "accent2": "#2b2b2b"}, "distintivo": "Amarillo solar: murallas, bólters y terquedad legendaria.",
   "relacionadas": ["ultramarines", "salamanders"]},
  {"slug": "white-scars", "nombre": "White Scars", "parent": "space-marines", "lema": "«¡Por el Khan y por el Emperador!»",
   "lore": "Jinetes de las estepas de Chogoris: ataque veloz, retirada y vuelta a atacar. Eluden el asedio y la guerra estática; la velocidad es su doctrina.",
   "color": {"accent": "#d9d9d9", "accent2": "#c0392b"}, "distintivo": "Blanco estepario y motos: la tormenta que pasa y corta.",
   "relacionadas": ["space-wolves", "ultramarines"]},
  {"slug": "iron-hands", "nombre": "Iron Hands", "parent": "space-marines", "lema": "«La carne es débil»",
   "lore": "Desprecian la carne y la reemplazan con máquina. Hijos de Ferrus Manus, creen que toda debilidad emocional es un fallo de diseño.",
   "color": {"accent": "#7d8491", "accent2": "#2b2b2b"}, "distintivo": "Acero y circuitos: el capítulo que se va mecanizando hermano a hermano.",
   "relacionadas": ["adeptus-mechanicus", "ultramarines"]},
  {"slug": "raven-guard", "nombre": "Raven Guard", "parent": "space-marines", "lema": "«La muerte llega en silencio»",
   "lore": "Maestros de la infiltración y el sabotaje. Hijos de Corvus Corax, ganan guerras antes de que el enemigo sepa que empezaron.",
   "color": {"accent": "#3a3f4a", "accent2": "#aab7c4"}, "distintivo": "Negro ala de cuervo: guerra de sombras y golpes quirúrgicos.",
   "relacionadas": ["deathwatch", "dark-angels"]},
  {"slug": "black-templars", "nombre": "Black Templars", "parent": "space-marines", "lema": "«¡Sin piedad! ¡Sin remordimiento! ¡Sin miedo!»",
   "lore": "Cruzados perpetuos que rechazaron el Codex para no dejar de luchar jamás. Odian al mutante, al hereje y al xeno con la misma eficacia.",
   "color": {"accent": "#14161a", "accent2": "#c8a24a"}, "distintivo": "Blanco y negro de cruzada: la única cruzada que nunca termina.",
   "relacionadas": ["adepta-sororitas", "imperial-fists"]},

  # Legiones Traidoras
  {"slug": "word-bearers", "nombre": "Word Bearers", "parent": "chaos-space-marines", "lema": "«La Palabra es la Verdad»",
   "lore": "Los primeros en caer y los verdaderos arquitectos de la Herejía. Su arma es la fe: convierten mundos enteros al Caos antes de disparar una sola bala.",
   "color": {"accent": "#8e2f2f", "accent2": "#c8a24a"}, "distintivo": "Pergaminos, cicatrices y sermones: el culto con ejército.",
   "relacionadas": ["thousand-sons", "chaos-daemons"]},
  {"slug": "night-lords", "nombre": "Night Lords", "parent": "chaos-space-marines", "lema": "«El terror es nuestra arma»",
   "lore": "Terroristas del vacío. No conquistan mundos: los quebrantan con miedo, tortura y oscuridad, y se marchan antes de que llegue la respuesta.",
   "color": {"accent": "#2c3e50", "accent2": "#aab7c4"}, "distintivo": "Azul noche y calaveras: la legión que quería ser temida, y lo consiguió.",
   "relacionadas": ["alpha-legion", "chaos-space-marines"]},
  {"slug": "iron-warriors", "nombre": "Iron Warriors", "parent": "chaos-space-marines", "lema": "«Hierro por dentro, hierro por fuera»",
   "lore": "Maestros de la guerra de asedio. Calculan la muerte de sus propios hermanos como un coste más, y ninguna fortaleza les ha sobrevivido jamás.",
   "color": {"accent": "#6e7b6a", "accent2": "#2b2b2b"}, "distintivo": "Gris trinchera y artillería: la guerra como problema de ingeniería.",
   "relacionadas": ["chaos-space-marines", "adeptus-mechanicus"]},
  {"slug": "alpha-legion", "nombre": "Alpha Legion", "parent": "chaos-space-marines", "lema": "«Yo soy Alpharius»",
   "lore": "Nadie sabe cuántos son ni qué quieren. Células dentro de células, mentiras dentro de verdades. Su lema es su única constante.",
   "color": {"accent": "#3f6e8c", "accent2": "#14161a"}, "distintivo": "Azul escama: la legión que puede ser cualquiera, en cualquier lado de la mesa.",
   "relacionadas": ["night-lords", "inquisicion"]},

  # Mundos Astronave
  {"slug": "ulthwe", "nombre": "Ulthwé", "parent": "aeldari", "lema": "«Vigilamos desde la sombra del Ojo»",
   "lore": "El Mundo Astronave que vigila el Ojo del Terror. Pragmáticos hasta la incomodidad, aceptan alianzas que otros jamás aceptarían.",
   "color": {"accent": "#4a4f5a", "accent2": "#8e44ad"}, "distintivo": "Gris ceniza y morado: los que más saben del Caos… y más lo usan.",
   "relacionadas": ["iyanden", "alaitoc"]},
  {"slug": "iyanden", "nombre": "Iyanden", "parent": "aeldari", "lema": "«Hasta la muerte, resistimos»",
   "lore": "Un mundo nave defendido por sus propios muertos: tras una invasión tiránida, Iyanden alinea guerreros espectro junto a los vivos.",
   "color": {"accent": "#d9b13b", "accent2": "#3e8e5a"}, "distintivo": "Dorado y verde: el mundo nave que se negó a morir.",
   "relacionadas": ["ulthwe", "ynnari"]},
  {"slug": "biel-tan", "nombre": "Biel-Tan", "parent": "aeldari", "lema": "«La espada veloz de Khaine»",
   "lore": "El mundo nave más marcial: el primero en desenvainar cuando el futuro se oscurece, y el que menos pregunta antes de hacerlo.",
   "color": {"accent": "#cfd8c2", "accent2": "#3e8e5a"}, "distintivo": "Blanco hueso y verde hoja: la guerra como deber sagrado.",
   "relacionadas": ["saim-hann", "ulthwe"]},
  {"slug": "alaitoc", "nombre": "Alaitoc", "parent": "aeldari", "lema": "«El bosque guarda la disciplina»",
   "lore": "Los guardianes de la disciplina: sus exploradores vigilan que ningún Aeldari se aparte del Camino… y ejecutan a quienes lo hacen.",
   "color": {"accent": "#4e7a5e", "accent2": "#cfd8c2"}, "distintivo": "Verde bosque: la senda más estricta y la más pura.",
   "relacionadas": ["ulthwe", "iyanden"]},
  {"slug": "saim-hann", "nombre": "Saim-Hann", "parent": "aeldari", "lema": "«El camino salvaje»",
   "lore": "Jinetes y motos que viven la senda del guerrero al borde del exceso, sin caer del todo. Velocidad como forma de vida.",
   "color": {"accent": "#b03a2e", "accent2": "#d9d9d9"}, "distintivo": "Rojo y blanco: el mundo nave sobre ruedas.",
   "relacionadas": ["biel-tan", "aeldari"]},

  # Dinastías Necronas
  {"slug": "szarekhan", "nombre": "Dinastía Szarekhan", "parent": "necrones", "lema": "«El Rey Silencioso ha vuelto»",
   "lore": "La dinastía del Rey Silencioso, que despierta con la galaxia entera como deuda pendiente.",
   "color": {"accent": "#3ddbb8", "accent2": "#0e6f5c"}, "distintivo": "Verde espectral real: el trono que reclama toda la galaxia.",
   "relacionadas": ["sautekh", "nihilakh"]},
  {"slug": "nihilakh", "nombre": "Dinastía Nihilakh", "parent": "necrones", "lema": "«Los sepulcros no se profanan»",
   "lore": "Guardianes de los mundos tumba: paciencia defensiva y castigo absoluto a quienes profanan sus tesoros.",
   "color": {"accent": "#c8a24a", "accent2": "#0e6f5c"}, "distintivo": "Dorado funerario: los guardianes que nunca se alejan de casa.",
   "relacionadas": ["szarekhan", "mephrit"]},
  {"slug": "novokh", "nombre": "Dinastía Novokh", "parent": "necrones", "lema": "«La Marea Roja no se detiene»",
   "lore": "La dinastía más agresiva: la primera en volver al campo de batalla y la última en aceptar una tregua.",
   "color": {"accent": "#c0392b", "accent2": "#0e6f5c"}, "distintivo": "Rojo sangre sobre metal: la guerra como primera respuesta.",
   "relacionadas": ["szarekhan", "sautekh"]},
  {"slug": "mephrit", "nombre": "Dinastía Mephrit", "parent": "necrones", "lema": "«La sentencia ya estaba escrita»",
   "lore": "Ejecutores del antiguo imperio: protocolos de aniquilación aplicados sin prisa y sin piedad.",
   "color": {"accent": "#d9b13b", "accent2": "#2b2b2b"}, "distintivo": "Dorado verdugo: los que firman la sentencia y la ejecutan.",
   "relacionadas": ["nihilakh", "szarekhan"]},
  {"slug": "sautekh", "nombre": "Dinastía Sautekh", "parent": "necrones", "lema": "«El imperio renace bajo nuestro trono»",
   "lore": "La dinastía que sueña con reconstruir el imperio necronio… bajo su propio trono, y con las demás dinastias de rodillas.",
   "color": {"accent": "#3ddbb8", "accent2": "#4a1f5e"}, "distintivo": "Verde y morado imperial: ambición de sesenta millones de años.",
   "relacionadas": ["szarekhan", "novokh"]},

  # Septos T'au
  {"slug": "tau-sept", "nombre": "Septo T'au", "parent": "tau-empire", "lema": "«Por el Bien Supremo»",
   "lore": "El septo fundador: doctrina estándar, Kauyon y Mont'ka, y la voz oficial del Bien Supremo.",
   "color": {"accent": "#3f7fbf", "accent2": "#d9d9d9"}, "distintivo": "Azul estándar: el manual de campaña hecho ejército.",
   "relacionadas": ["viorla", "borkan"]},
  {"slug": "viorla", "nombre": "Septo Vior'la", "parent": "tau-empire", "lema": "«El viento que mata»",
   "lore": "Doctrina de emboscadas y golpes rápidos desde las sombras: el septo que prefiere ganar antes de ser visto.",
   "color": {"accent": "#7a4bb8", "accent2": "#d9d9d9"}, "distintivo": "Morado tormenta: la guerra desde la oscuridad.",
   "relacionadas": ["tau-sept", "farsight-enclaves"]},
  {"slug": "dalyth", "nombre": "Septo Dal'yth", "parent": "tau-empire", "lema": "«La garra dorada»",
   "lore": "Paciencia, elegancia y una guerra que parece una partida de ajedrez jugada a siglos.",
   "color": {"accent": "#c8a24a", "accent2": "#3f7fbf"}, "distintivo": "Dorado diplomático: el septo más refinado.",
   "relacionadas": ["tau-sept", "borkan"]},
  {"slug": "borkan", "nombre": "Septo Bork'an", "parent": "tau-empire", "lema": "«El trueno paciente»",
   "lore": "Potencia de fuego constante: posiciones preparadas y una artillería que no perdona el más mínimo error.",
   "color": {"accent": "#4e7a5e", "accent2": "#d9d9d9"}, "distintivo": "Verde artillero: el septo de los que calculan dos veces.",
   "relacionadas": ["tau-sept", "dalyth"]},
  {"slug": "farsight-enclaves", "nombre": "Enclaves de Farsight", "parent": "tau-empire", "lema": "«El Bien Supremo, a nuestra manera»",
   "lore": "Los enclaves que rompieron con los Etéreos tras la cruzada de Farsight: el mismo ideal, sin obediencia ciega.",
   "color": {"accent": "#c0392b", "accent2": "#d9d9d9"}, "distintivo": "Rojo disidente: la herejía más leal del imperio t'au.",
   "relacionadas": ["viorla", "tau-sept"]},

  # Flotas Enjambre
  {"slug": "leviathan", "nombre": "Flota Enjambre Leviatán", "parent": "tiranidos", "lema": "«La marea que devora mundos»",
   "lore": "La flota que da nombre a la era actual: pinzas que atacan desde el suelo y desde el cielo a la vez.",
   "color": {"accent": "#7d3ba3", "accent2": "#8e44ad"}, "distintivo": "Púrpura y hueso: la amenaza principal del M42.",
   "relacionadas": ["behemoth", "kraken"]},
  {"slug": "behemoth", "nombre": "Flota Enjambre Behemoth", "parent": "tiranidos", "lema": "«El hambre frontal»",
   "lore": "La primera gran marea: fuerza frontal brutal, sin sutileza y sin freno. Murió… y algo de ella sigue creciendo.",
   "color": {"accent": "#b33b3b", "accent2": "#8e44ad"}, "distintivo": "Rojo colosal: la carga que no se puede detener.",
   "relacionadas": ["leviathan", "kraken"]},
  {"slug": "kraken", "nombre": "Flota Enjambre Kraken", "parent": "tiranidos", "lema": "«La garra que desangra»",
   "lore": "Columnas de asalto independientes que desangran al objetivo por mil heridas a la vez.",
   "color": {"accent": "#c94f3a", "accent2": "#8e44ad"}, "distintivo": "Rojo y hueso tentacular: la flota de los frentes infinitos.",
   "relacionadas": ["leviathan", "behemoth"]}
]

# Fusionar con existentes (evitar duplicados por slug)
existing_slugs = {f["slug"] for f in data["facciones"]}
added = 0
for fac in facciones_40k:
    if fac["slug"] not in existing_slugs:
        data["facciones"].append(fac)
        existing_slugs.add(fac["slug"])
        added += 1

factions_file.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Upgrade 4a aplicado: {added} facciones 40K añadidas. Total: {len(data['facciones'])}.")