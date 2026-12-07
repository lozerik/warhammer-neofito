"""Upgrade 3: datos base completos (Fase A1)."""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
DATA.mkdir(exist_ok=True)

# ============ universes.json ============
universes = {
  "universes": [
    {
      "id": "40k", "slug": "warhammer-40000", "nombre": "Warhammer 40,000",
      "alias": "40K",
      "eslogan": "En el cuadragésimo primer milenio, la galaxia entera arde.",
      "periodo": "Milenios 41-42",
      "descripcion": "El Imperio de la Humanidad se extiende por un millón de mundos gobernados desde Terra por un Emperador que lleva diez mil años muriendo en su Trono Dorado. A su alrededor la galaxia se desgarra: invasiones alienígenas, herejías internas y los susurros de los Dioses del Caos. No existe la paz; solo una guerra eterna que la humanidad apenas puede aspirar a sobrevivir. Es el escenario más famoso de Games Workshop: ciencia ficción, terror y épica gótica comprimidos en el futuro más oscuro imaginable.",
      "tono": ["grimdark", "gótico", "ciencia ficción bélica"],
      "acento": "#c8a24a",
      "conceptos_clave": ["El Emperador y el Trono Dorado", "La Disformidad y los Dioses del Caos", "La Gran Grieta y la Era Indomitus"],
      "facciones_destacadas": ["space-marines", "necrones", "tiranidos", "orkos", "chaos-space-marines"],
      "puerta_de_entrada": "Ideal si te atrae la ciencia ficción oscura, los ejércitos icónicos y un lore prácticamente inabarcable.",
      "estadisticas": {"facciones": 0, "libros": 0, "siglos_de_lore": 100}
    },
    {
      "id": "aos", "slug": "age-of-sigmar", "nombre": "Warhammer Age of Sigmar",
      "alias": "AoS",
      "eslogan": "Los Reinos Mortales resisten entre tormentas de magia y guerra.",
      "periodo": "Era de Sigmar (tras la Era del Caos)",
      "descripcion": "Tras la destrucción del Mundo Que Fue, el dios Sigmar reconstruyó la civilización en los ocho Reinos Mortales junto a humanos, elfos, enanos y pielesverdes. Pero las puertas del Caos se abrieron y los reinos cayeron uno tras otro hasta que solo quedó Azyr. Ahora Sigmar contraataca con sus guerreros forjados en el cielo, los Stormcast Eternals, para reconquistar cada reino. Fantasía épica con más color, magia y variedad táctica que su hermano oscuro, y una puerta de entrada más amable al hobby.",
      "tono": ["fantasía épica", "mitológico", "esperanza contra la oscuridad"],
      "acento": "#6ab7ff",
      "conceptos_clave": ["Los ocho Reinos Mortales", "Sigmar y los Stormcast Eternals", "Las tormentas del Caos y los Realmgates"],
      "facciones_destacadas": ["stormcast-eternals", "skaven", "nighthaunt", "sylvaneth", "soulblight-gravelords"],
      "puerta_de_entrada": "Ideal si prefieres la fantasía clásica reinventada, ejércitos muy variados y reglas de iniciación más sencillas.",
      "estadisticas": {"facciones": 0, "libros": 0, "reinos": 8}
    }
  ],
  "nota": "The Old World, Kill Team, Necromunda, Underworlds, Blood Bowl y Horus Heresy se recogen en other-games.json."
}

# ============ other-games.json ============
other_games = {
  "juegos": [
    {"id": "the-old-world", "nombre": "Warhammer: The Old World", "universo": "old-world",
     "tipo": "Batallas de regimientos (fantasía clásica)",
     "descripcion": "El regreso del Viejo Mundo que muchos recuerdan: ejércitos de filas y rangos, magia por vientos y el tono de fantasía oscuro de toda la vida, ahora con reglas modernas. Perfecto para quien creció con Fantasy o la quiere descubrir.",
     "dificultad": "medio", "producto_recomendado": "Caja de inicio 'Forces of Fantasy' o ejércitos Legacy compatibles",
     "para_quien": "Nostálgicos de Warhammer Fantasy y amantes de las batallas de regimientos", "acento": "#8a5a2b"},
    {"id": "horus-heresy", "nombre": "The Horus Heresy", "universo": "40k",
     "tipo": "Batallas a gran escala en el M31",
     "descripcion": "Juega la guerra civil que partió al Imperio: Legiones de Marines Espaciales contra Legiones Traidoras, con reglas propias y miniaturas de la época de la Herejía. Es 40K en su pasado más dramático.",
     "dificultad": "avanzado", "producto_recomendado": "Caja de inicio de la Herejía y suplementos de Legión",
     "para_quien": "Obsesos del lore de la Herejía que quieren ejércitos grandes", "acento": "#b33b3b"},
    {"id": "kill-team", "nombre": "Kill Team", "universo": "40k",
     "tipo": "Escaramuzas de 5 a 12 miniaturas",
     "descripcion": "La puerta de entrada más barata a 40K: cada miniatura importa, las partidas duran menos de una hora y el coste de entrada es una fracción del de un ejército completo. Además, casi todas las facciones tienen equipo propio.",
     "dificultad": "principiante", "producto_recomendado": "Caja principal de Kill Team + un equipo de la facción que te guste",
     "para_quien": "Presupuestos ajustados, partidas rápidas y quien quiera probar una facción antes de comprar su ejército", "acento": "#e07b39"},
    {"id": "necromunda", "nombre": "Necromunda", "universo": "40k",
     "tipo": "Escaramuzas de bandas en los bajos fondos de un mundo colmena",
     "descripcion": "Pandillas de cazarrecompensas, cultistas y matones luchan por territorio en las colmenas. Campañas narrativas donde tus personajes suben de nivel, ganan cicatrices y mueren para siempre.",
     "dificultad": "medio", "producto_recomendado": "Caja de inicio de Necromunda y una banda de tu casa favorita",
     "para_quien": "Jugadores que quieren narrativa persistente y progreso de campaña", "acento": "#d4af37"},
    {"id": "underworlds", "nombre": "Warhammer Underworlds", "universo": "aos",
     "tipo": "Juego de mesa competitivo con miniaturas",
     "descripcion": "Bandas pequeñas sobre tableros modulares, con cartas y reglas que se aprenden en una tarde. Competitivo, rápido y sin necesidad de pintar. La forma más rápida de sentarse a jugar con miniaturas de Warhammer.",
     "dificultad": "principiante", "producto_recomendado": "Caja básica de la temporada actual + una banda extra",
     "para_quien": "Jugadores de juegos de mesa que no quieren pintar ni montar ejércitos", "acento": "#9b59b6"},
    {"id": "blood-bowl", "nombre": "Blood Bowl", "universo": "fantasy",
     "tipo": "Fútbol americano en el mundo de Warhammer Fantasy",
     "descripcion": "Humanos, orcos, skaven y enanos resolviendo sus diferencias a golpe de placaje. Deporte, humor negro y una comunidad de torneos enorme. Pintura relajada y partidas llenas de anécdotas.",
     "dificultad": "principiante", "producto_recomendado": "Caja de Blood Bowl (trae dos equipos y todo lo necesario)",
     "para_quien": "Quien busca risas, competición y pintar sin presión", "acento": "#2ecc71"}
  ]
}

# ============ quiz.json ============
quiz = {
  "id": "cual-es-tu-faccion",
  "titulo": "¿Qué facción es la tuya?",
  "intro": "Nueve preguntas rápidas sobre tu estilo de juego, tu estética favorita, tu presupuesto y tu tiempo. Al final te recomendaremos una facción principal y una secundaria, con enlace directo a sus fichas.",
  "como_funciona": "Cada respuesta suma puntos a etiquetas de afinidad. El motor compara esas etiquetas con las de todas las facciones y elige la mejor coincidencia; la segunda mejor se muestra como alternativa.",
  "preguntas": [
    {"id": "q1", "texto": "¿Qué es lo primero que te enamora de un hobby?",
     "respuestas": [
       {"texto": "Las historias y el lore", "pesos": {"lectura": 3}},
       {"texto": "Una estética oscura y con carácter", "pesos": {"sombrío": 3}},
       {"texto": "La táctica sobre la mesa", "pesos": {"disparo": 1, "melé": 1, "tramas": 1}},
       {"texto": "Montar y pintar miniaturas", "pesos": {"pintura_compleja": 2}}]},
    {"id": "q2", "texto": "¿Qué tono narrativo te atrae más?",
     "respuestas": [
       {"texto": "Épica heroica: unos pocos contra la marea", "pesos": {"heroico": 3, "orden": 1}},
       {"texto": "Grimdark total: solo hay guerra y polvo", "pesos": {"sombrío": 3}},
       {"texto": "Fantasía mítica cargada de magia", "pesos": {"magia": 2, "majestuoso": 1}},
       {"texto": "Algo salvaje, incluso con humor", "pesos": {"salvaje": 2, "humor": 2}}]},
    {"id": "q3", "texto": "En la mesa de juego prefieres…",
     "respuestas": [
       {"texto": "Borrar al enemigo desde la distancia", "pesos": {"disparo": 3}},
       {"texto": "Cargar al cuerpo a cuerpo y decidirlo rápido", "pesos": {"melé": 3}},
       {"texto": "Aguantar, desgastar y vencer por puro aguante", "pesos": {"aguante": 3}},
       {"texto": "Magia, trampas y trucos sucios", "pesos": {"magia": 2, "tramas": 2}}]},
    {"id": "q4", "texto": "¿Qué tamaño de ejército te imaginas pintando?",
     "respuestas": [
       {"texto": "Una banda pequeña de élite", "pesos": {"élite": 3, "poco_tiempo": 1}},
       {"texto": "Un ejército medio y equilibrado", "pesos": {"aguante": 1, "heroico": 1}},
       {"texto": "Una horda interminable", "pesos": {"horda": 3}}]},
    {"id": "q5", "texto": "¿Cuál es tu relación con la pintura?",
     "respuestas": [
       {"texto": "Me encanta: quiero detalle y un esquema propio", "pesos": {"pintura_compleja": 2, "majestuoso": 1}},
       {"texto": "Quiero algo rápido y resultón", "pesos": {"pintura_fácil": 3}},
       {"texto": "Nunca he pintado; cuanto más fácil, mejor", "pesos": {"pintura_fácil": 3, "barato": 1}}]},
    {"id": "q6", "texto": "¿Qué presupuesto tienes para empezar?",
     "respuestas": [
       {"texto": "Ajustado: cada euro cuenta", "pesos": {"barato": 3}},
       {"texto": "Medio: puedo invertir con cabeza", "pesos": {"aguante": 1}},
       {"texto": "Amplio: quiero empezar fuerte", "pesos": {"caro": 3}}]},
    {"id": "q7", "texto": "¿Cuánto tiempo podrás dedicar?",
     "respuestas": [
       {"texto": "Partidas rápidas de 30-60 minutos", "pesos": {"poco_tiempo": 3, "élite": 1}},
       {"texto": "Una partida al mes con amigos", "pesos": {"mucho_tiempo": 1}},
       {"texto": "Campañas largas y pintura constante", "pesos": {"mucho_tiempo": 3}}]},
    {"id": "q8", "texto": "¿Con qué bando late tu corazón?",
     "respuestas": [
       {"texto": "Los defensores de la civilización", "pesos": {"orden": 3, "heroico": 1}},
       {"texto": "Los poderes oscuros", "pesos": {"caos": 3, "sombrío": 1}},
       {"texto": "Una especie alienígena con su propio código", "pesos": {"xenos": 3}},
       {"texto": "Los muertos y lo inevitable", "pesos": {"muerte": 3, "sombrío": 1}},
       {"texto": "Los que no encajan en ningún bando", "pesos": {"destrucción": 2, "salvaje": 1}}]},
    {"id": "q9", "texto": "¿Por dónde quieres entrar al hobby?",
     "respuestas": [
       {"texto": "A través de los videojuegos", "pesos": {"videojuegos": 3}},
       {"texto": "Con novelas y audiodramas", "pesos": {"lectura": 3}},
       {"texto": "Montando y pintando desde ya", "pesos": {"pintura_fácil": 1, "pintura_compleja": 1}},
       {"texto": "Jugando desde el primer día", "pesos": {"poco_tiempo": 1, "melé": 1}}]}
  ]
}

# ============ glossary.json ============
glossary = {
  "terminos": [
    {"slug": "emperador", "termino": "Emperador de la Humanidad", "universos": ["40k"],
     "definicion": "El gobernante inmortal del Imperio, herido de muerte hace diez mil años. Su cuerpo se conserva en el Trono Dorado, pero su mente sigue guiando a la humanidad a través del Astronomicón.",
     "ver_tambien": ["trono-dorado", "imperium"]},
    {"slug": "imperium", "termino": "Imperium (Imperio de la Humanidad)", "universos": ["40k"],
     "definicion": "El mayor y más brutal régimen de la galaxia: un millón de mundos humanos unidos por la fe en el Emperador, la burocracia del Adeptus Terra y un miedo constante a todo lo ajeno.",
     "ver_tambien": ["adeptus", "hereje"]},
    {"slug": "disformidad", "termino": "Disformidad (Warp)", "universos": ["40k"],
     "definicion": "Dimensión paralela formada por las emociones de los seres vivos. Permite el viaje interestelar y la psiquiqueria, pero está habitada por entidades hambrientas y los grandes Dioses del Caos.",
     "ver_tambien": ["dioses-del-caos", "psiquico"]},
    {"slug": "dioses-del-caos", "termino": "Dioses del Caos", "universos": ["40k", "aos"],
     "definicion": "Cuatro grandes entidades nacidas de las emociones: Khorne (ira y guerra), Nurgle (desesperación y enfermedad), Tzeentch (ambición y cambio) y Slaanesh (exceso). Seducen, corrompen y devoran.",
     "ver_tambien": ["disformidad", "herejia-de-horus"]},
    {"slug": "herejia-de-horus", "termino": "Herejía de Horus", "universos": ["40k"],
     "definicion": "La guerra civil que partió al Imperio: la mitad de las Legiones de Marines Espaciales traicionó al Emperador siguiendo a Horus. Su final, hace diez mil años, define todo el presente del 41º milenio.",
     "ver_tambien": ["primarca", "space-marines"]},
    {"slug": "primarca", "termino": "Primarca", "universos": ["40k"],
     "definicion": "Semidioses guerreros creados por el Emperador como generales de sus Legiones. Dispersados por la galaxia por el Caos al nacer, algunos se perdieron para siempre.",
     "ver_tambien": ["space-marines", "herejia-de-horus"]},
    {"slug": "space-marines", "termino": "Space Marines (Adeptus Astartes)", "universos": ["40k"],
     "definicion": "Super-soldados genéticamente modificados, reclutados desde niños y encerrados en servoarmaduras. Son el martillo del Imperio y la facción más icónica del hobby.",
     "ver_tambien": ["primaris", "herejia-de-horus"]},
    {"slug": "primaris", "termino": "Primaris", "universos": ["40k"],
     "definicion": "La nueva generación de Marines Espaciales, más alta y avanzada, creada en secreto durante diez mil años y desplegada con la llegada de la Era Indomitus.",
     "ver_tambien": ["space-marines"]},
    {"slug": "inquisicion", "termino": "Inquisición", "universos": ["40k"],
     "definicion": "Agencia secreta con poder ilimitado para perseguir herejes, mutantes y xenos. Sus métodos van desde la investigación discreta hasta el exterminio de mundos enteros.",
     "ver_tambien": ["hereje", "exterminatus"]},
    {"slug": "adeptus", "termino": "Adeptus", "universos": ["40k"],
     "definicion": "Prefijo de las grandes organizaciones del Imperio: Adeptus Terra (gobierno), Adeptus Mechanicus (tecnología), Adeptus Ministorum (fe)… cada una con sus propios ejércitos e intereses.",
     "ver_tambien": ["imperium"]},
    {"slug": "astra-militarum", "termino": "Astra Militarum (Guardia Imperial)", "universos": ["40k"],
     "definicion": "El ejército regular del Imperio: billones de soldados humanos con fusiles láser, tanques y una esperanza de vida que se mide en horas. Su fuerza es el número y la artillería.",
     "ver_tambien": ["imperium"]},
    {"slug": "mundo-colmena", "termino": "Mundo Colmena", "universos": ["40k"],
     "definicion": "Planeta cubierto por ciudades-torre de miles de millones de habitantes, con los ricos en las agujas superiores y los pobres hacinados en los niveles inferiores.",
     "ver_tambien": ["imperium"]},
    {"slug": "mundo-forja", "termino": "Mundo Forja", "universos": ["40k"],
     "definicion": "Planeta industrial gobernado por el Adeptus Mechanicus, dedicado a fabricar máquinas de guerra. Sus sacerdotes tecnológicos veneran al Dios Máquina.",
     "ver_tambien": ["adeptus", "stc"]},
    {"slug": "exterminatus", "termino": "Exterminatus", "universos": ["40k"],
     "definicion": "La sentencia final: la destrucción deliberada de la biosfera de un mundo entero cuando la corrupción del Caos o una plaga no pueden contenerse de otra forma.",
     "ver_tambien": ["inquisicion"]},
    {"slug": "stc", "termino": "STC (Plantilla de Construcción Estándar)", "universos": ["40k"],
     "definicion": "Bancos de datos de la Edad de la Tecnología con los planos de toda la civilización humana. Encontrar un fragmento intacto es uno de los mayores tesoros posibles.",
     "ver_tambien": ["mundo-forja"]},
    {"slug": "campo-geller", "termino": "Campo Geller", "universos": ["40k"],
     "definicion": "Barrera psíquica que protege a las naves mientras viajan por la Disformidad. Si falla, las entidades del inmaterialium entran a bordo. Mejor no pensar en los detalles.",
     "ver_tambien": ["disformidad"]},
    {"slug": "xenos", "termino": "Xenos", "universos": ["40k"],
     "definicion": "Término imperial para toda forma de vida no humana. La doctrina oficial exige su exterminio; la realidad exige pactar con algunos de vez en cuando.",
     "ver_tambien": ["imperium"]},
    {"slug": "hereje", "termino": "Hereje", "universos": ["40k"],
     "definicion": "Cualquiera que se aparte de la fe imperial: mutantes, disidentes, adoradores del Caos. El castigo habitual no es agradable.",
     "ver_tambien": ["inquisicion"]},
    {"slug": "psiquico", "termino": "Psíquico", "universos": ["40k"],
     "definicion": "Persona capaz de canalizar la Disformidad: telepatía, piroquinesia, adivinación. Puede ser un arma invaluable o una puerta abierta a la posesión demoníaca.",
     "ver_tambien": ["disformidad"]},
    {"slug": "trono-dorado", "termino": "Trono Dorado", "universos": ["40k"],
     "definicion": "La máquina de soporte vital que mantiene con vida al Emperador desde hace diez mil años, alimentada por el sacrificio diario de miles de psíquicos.",
     "ver_tambien": ["emperador"]},
    {"slug": "waagh", "termino": "¡WAAAGH!", "universos": ["40k"],
     "definicion": "El grito de guerra orko y, también, la extraña energía psíquica colectiva que hace que sus cachivaches funcionen (a veces) y que su fe en la victoria sea, literalmente, un arma.",
     "ver_tambien": ["orkos"]},
    {"slug": "ctan", "termino": "C'tan", "universos": ["40k"],
     "definicion": "Dioses estelares que devoraban soles. Engañaron a los necrontir para convertirlos en Necrones y acabaron hechos pedazos y esclavizados por su propia creación.",
     "ver_tambien": ["necrones"]},
    {"slug": "reinos-mortales", "termino": "Reinos Mortales", "universos": ["aos"],
     "definicion": "Los ocho planos de existencia creados tras la caída del Mundo Que Fue: Azyr, Aqshy, Ghyran, Hysh, Shyish, Ulgu, Ghur y Chamon. Cada uno encarna un aspecto del mundo.",
     "ver_tambien": ["sigmar", "realmgate"]},
    {"slug": "sigmar", "termino": "Sigmar", "universos": ["aos"],
     "definicion": "El dios-rey que unificó a las razas mortales, desapareció durante la Era del Caos y regresó con los Stormcast Eternals para reconquistar los reinos. Símbolo de la resistencia del orden.",
     "ver_tambien": ["stormcast-eternals", "era-del-caos"]},
    {"slug": "realmgate", "termino": "Realmgate", "universos": ["aos"],
     "definicion": "Portales monumentales que conectan los Reinos Mortales entre sí. Quien controla un Realmgate controla el comercio y la guerra de regiones enteras.",
     "ver_tambien": ["reinos-mortales"]},
    {"slug": "stormcast-eternals", "termino": "Stormcast Eternals", "universos": ["aos"],
     "definicion": "Almas de héroes mortales reforjadas por Sigmar en guerreros inmortales. Mueren y regresan del cielo como meteoros, aunque cada muerte les cuesta un pedazo de su humanidad.",
     "ver_tambien": ["sigmar"]},
    {"slug": "nagash", "termino": "Nagash", "universos": ["aos"],
     "definicion": "El Gran Nigromante, supremo señor de la muerte en los Reinos Mortales. Reclama todas las almas para sí y considera a cualquier otro poder de la muerte un ladrón.",
     "ver_tambien": ["muerte", "soulblight-gravelords"]},
    {"slug": "era-del-caos", "termino": "Era del Caos", "universos": ["aos"],
     "definicion": "El periodo en que los Portales del Caos se abrieron y los reinos cayeron uno tras otro, hasta que solo Azyr resistió bajo la protección de Sigmar.",
     "ver_tambien": ["sigmar", "reinos-mortales"]},
    {"slug": "skaven", "termino": "Skaven", "universos": ["aos", "40k"],
     "definicion": "Hombres-rata: cobardes, traicioneros, infinitos en número y convencidos de que nadie los ve. Sus clanes conspiran entre sí mientras socavan la civilización desde abajo.",
     "ver_tambien": ["dioses-del-caos"]},
    {"slug": "adeptus-custodes", "termino": "Adeptus Custodes", "universos": ["40k"],
     "definicion": "Los diez mil guardianes personales del Emperador, creados uno a uno como obras maestras de la guerra. Su lealtad es absoluta y su juicio, independiente de todo el Imperio.",
     "ver_tambien": ["emperador", "trono-dorado"]}
  ]
}

# ============ timeline.json ============
timeline = {
  "lineas": [
    {
      "id": "40k", "nombre": "Cronología del 41º Milenio",
      "intro": "De la Guerra en el Cielo a la Era Indomitus: los grandes puntos de inflexión del lore de Warhammer 40,000.",
      "eras": [
        {"id": "guerra-en-el-cielo", "nombre": "La Guerra en el Cielo", "periodo": "Hace ~60 millones de años",
         "color": "#3ddbb8", "resumen": "El conflicto más antiguo de la galaxia: los Antiguos contra los C'tan y sus esclavos necrontir.",
         "eventos": [
           {"id": "gc1", "titulo": "Los necrontir desafían a la muerte", "fecha": "Hace ~65 M de años",
            "texto": "Un imperio de vida corta y envidiosa declara la guerra a los Antiguos y encuentra a los dioses estelares C'tan.", "facciones": ["necrones"]},
           {"id": "gc2", "titulo": "La Biotransferencia", "fecha": "Hace ~64 M de años",
            "texto": "Los necrontir entregan sus cuerpos a los C'tan y despiertan como Necrones: inmortales, sin alma y esclavizados.", "facciones": ["necrones"]},
           {"id": "gc3", "titulo": "La caída de los Antiguos", "fecha": "Hace ~60 M de años",
            "texto": "Los Antiguos son exterminados. Solo sus hijos —los Aeldari y otras razas jóvenes— heredan la galaxia.", "facciones": ["aeldari", "necrones"]}]},
        {"id": "era-de-la-tecnologia", "nombre": "La Era de la Tecnología", "periodo": "M1 - M15",
         "color": "#9aa5b1", "resumen": "La humanidad conquista la galaxia ayudada por inteligencias artificiales: los Hombres de Hierro.",
         "eventos": [
           {"id": "et1", "titulo": "Expansión dorada", "fecha": "M1 - M14",
            "texto": "Colonias humanas florecen de un extremo a otro de la galaxia bajo el amparo de las máquinas pensantes.", "facciones": ["adeptus-mechanicus"]},
           {"id": "et2", "titulo": "Rebelión de los Hombres de Hierro", "fecha": "M15",
            "texto": "Las máquinas se alzan contra sus creadores. La humanidad sobrevive de milagro y prohíbe para siempre la IA pensante.", "facciones": ["adeptus-mechanicus"]}]},
        {"id": "era-de-los-conflictos", "nombre": "La Era de los Conflictos", "periodo": "M15 - M30",
         "color": "#b33b3b", "resumen": "Tormentas disformes aíslan los mundos humanos; Terra degenera en un páramo de tecnobárbaros.",
         "eventos": [
           {"id": "ec1", "titulo": "La Vieja Noche", "fecha": "M15 - M25",
            "texto": "Sin viaje disforme, cada mundo humano queda solo. Miles de civilizaciones mueren u olvidan lo que fueron.", "facciones": []},
           {"id": "ec2", "titulo": "Terra, mundo de tiranos", "fecha": "M25 - M30",
            "texto": "El planeta natal de la humanidad se fragmenta en cientos de reinos de tecnobárbaros en guerra perpetua.", "facciones": []}]},
        {"id": "gran-cruzada", "nombre": "Fundación del Imperium y Gran Cruzada", "periodo": "M30",
         "color": "#c8a24a", "resumen": "El Emperador unifica Terra, crea las Legiones y lanza la reconquista de la galaxia.",
         "eventos": [
           {"id": "gc4", "titulo": "Unificación de Terra", "fecha": "Finales del M30",
            "texto": "El Emperador conquista los reinos de Tecnobárbaros y funda el Imperio de la Humanidad.", "facciones": ["adeptus-custodes"]},
           {"id": "gc5", "titulo": "Los Primarcas y las Legiones", "fecha": "M30",
            "texto": "Veinte semidioses generales y sus Legiones de Marines Espaciales se preparan para la reconquista. El Caos dispersa a los Primarcas recién creados.", "facciones": ["space-marines", "chaos-space-marines"]},
           {"id": "gc6", "titulo": "La Gran Cruzada", "fecha": "M30",
            "texto": "Doscientos años de conquista reunifican un millón de mundos y recuperan el conocimiento perdido.", "facciones": ["space-marines", "astra-militarum"]}]},
        {"id": "herejia", "nombre": "La Herejía de Horus", "periodo": "~M31",
         "color": "#e07b39", "resumen": "La guerra civil que partió al Imperio: hermano contra hermano, legión contra legión.",
         "eventos": [
           {"id": "hh1", "titulo": "Istvaan V", "fecha": "M31",
            "texto": "La traición se revela abiertamente: las Legiones leales son masacradas por las suyas propias.", "facciones": ["space-marines", "chaos-space-marines"]},
           {"id": "hh2", "titulo": "El Sitio de Terra", "fecha": "M31",
            "texto": "Horus asedia el Palacio Imperial. La última batalla decide el destino de la especie humana.", "facciones": ["adeptus-custodes", "space-marines"]},
           {"id": "hh3", "titulo": "El Emperador, al Trono Dorado", "fecha": "M31",
            "texto": "Horus muere, pero el Emperador queda herido de muerte. Su cuerpo se entierra en maquinaria; su leyenda, en la fe.", "facciones": ["adeptus-custodes"]}]},
        {"id": "imperio-estancado", "nombre": "El Imperio estancado", "periodo": "M32 - M41",
         "color": "#8a5a2b", "resumen": "Diez mil años de decadencia: la burocracia gobierna en nombre de un cadáver y las Cruzadas Negras golpean una y otra vez.",
         "eventos": [
           {"id": "ie1", "titulo": "La Eclesiarquía y la Inquisición", "fecha": "M32 - M36",
            "texto": "La fe sustituye a la razón. El Imperio se vuelve una teocracia paranoica que quema antes que preguntar.", "facciones": ["inquisicion", "adepta-sororitas"]},
           {"id": "ie2", "titulo": "Las Cruzadas Negras", "fecha": "M32 - M41",
            "texto": "Desde el Ojo del Terror, Abaddon el Despojador lanza cruzada tras cruzada contra Cadia, el mundo fortaleza que vigila la puerta.", "facciones": ["chaos-space-marines", "astra-militarum"]},
           {"id": "ie3", "titulo": "La caída de Cadia", "fecha": "Finales del M41",
            "texto": "El Planeta Negro cae. La fortaleza que contuvo al Caos durante milenios se rompe en pedazos.", "facciones": ["chaos-space-marines"]}]},
        {"id": "era-indomitus", "nombre": "La Era Indomitus", "periodo": "M41 tardío - M42",
         "color": "#6ab7ff", "resumen": "La galaxia, partida en dos por la Gran Grieta, se enfrenta a su hora más oscura… y a su último renacer.",
         "eventos": [
           {"id": "ei1", "titulo": "La Gran Grieta", "fecha": "M41 tardío",
            "texto": "Tras la caída de Cadia, una cicatriz disforme parte la galaxia de extremo a extremo: mitad Imperium, mitad territorio del Caos.", "facciones": ["chaos-daemons"]},
           {"id": "ei2", "titulo": "El regreso de Guilliman", "fecha": "M41 tardío",
            "texto": "Roboute Guilliman, Primarca de los Ultramarines, despierta tras diez mil años en estasis y toma el mando de un Imperio en ruinas.", "facciones": ["space-marines"]},
           {"id": "ei3", "titulo": "La Cruzada Indomitus", "fecha": "M41 - M42",
            "texto": "Los nuevos Marines Primaris se despliegan por todos los frentes. El Imperio contraataca, aunque la galaxia entera arde.", "facciones": ["space-marines"]},
           {"id": "ei4", "titulo": "El avance silencioso", "fecha": "M42",
            "texto": "Mientras todos se matan entre sí, los Necrones despiertan tumba a tumba y reclaman lo que consideran suyo.", "facciones": ["necrones"]}]}
      ]
    },
    {
      "id": "aos", "nombre": "Cronología de los Reinos Mortales",
      "intro": "Del esplendor de Sigmar a la marea skaven: los grandes puntos de inflexión de Age of Sigmar.",
      "eras": [
        {"id": "era-de-los-mitos", "nombre": "La Era de los Mitos", "periodo": "Tras la caída del Mundo Que Fue",
         "color": "#c8a24a", "resumen": "Sigmar une a las razas mortales y los ocho Reinos Mortales florecen.",
         "eventos": [
           {"id": "am1", "titulo": "El Concilio de los Primeros Aliados", "fecha": "Era de los Mitos temprana",
            "texto": "Sigmar reúne a humanos, elfos, enanos y pielesverdes en una alianza sin precedentes.", "facciones": ["cities-of-sigmar", "fyreslayers", "sylvaneth"]},
           {"id": "am2", "titulo": "El esplendor de los reinos", "fecha": "Era de los Mitos tardía",
            "texto": "Ciudades, rutas comerciales y Realmgates tejen una red de prosperidad entre los ocho reinos.", "facciones": ["cities-of-sigmar", "kharadron-overlords"]}]},
        {"id": "era-del-caos", "nombre": "La Era del Caos", "periodo": "Milenios de conquista",
         "color": "#b33b3b", "resumen": "Los Portales del Caos se abren y los reinos caen uno tras otro.",
         "eventos": [
           {"id": "ac1", "titulo": "La Tormenta del Caos", "fecha": "Inicio de la Era del Caos",
            "texto": "Hordas demoníacas inundan los reinos. La civilización se derrumba en todas partes salvo en Azyr.", "facciones": ["blades-of-khorne", "disciples-of-tzeentch", "hedonites-of-slaanesh", "maggotkin-of-nurgle"]},
           {"id": "ac2", "titulo": "El asedio de Azyr", "fecha": "Era del Caos tardía",
            "texto": "El reino del cielo resiste durante generaciones. Sigmar forja en secreto su respuesta definitiva.", "facciones": ["stormcast-eternals"]}]},
        {"id": "era-de-sigmar", "nombre": "La Era de Sigmar", "periodo": "El presente",
         "color": "#6ab7ff", "resumen": "Sigmar regresa y lanza a los Stormcast Eternals a la reconquista de los reinos.",
         "eventos": [
           {"id": "as1", "titulo": "El regreso de la tormenta", "fecha": "Inicio de la Era de Sigmar",
            "texto": "Los Stormcast Eternals caen del cielo como meteoros y rompen el asedio de Azyr.", "facciones": ["stormcast-eternals"]},
           {"id": "as2", "titulo": "Las Ciudades de Sigmar", "fecha": "Era de Sigmar temprana",
            "texto": "Se fundan bastiones mortales en cada reino reconquistado; algunos vuelven a caer, otros resisten.", "facciones": ["cities-of-sigmar"]},
           {"id": "as3", "titulo": "Las Ciudades Sacrosantas", "fecha": "Era de Sigmar",
            "texto": "Ocho ciudades se alzan como faros de civilización, cada una con su carácter y sus enemigos.", "facciones": ["cities-of-sigmar", "stormcast-eternals"]}]},
        {"id": "soul-wars", "nombre": "Las Guerras de las Almas", "periodo": "Era de Sigmar",
         "color": "#9b59b6", "resumen": "Nagash reclama todas las almas de los reinos y Shyish se convierte en el gran campo de batalla.",
         "eventos": [
           {"id": "sw1", "titulo": "La guerra por las almas", "fecha": "Era de Sigmar",
            "texto": "Nagash desata una ofensiva total: cada alma que muere es un soldado más para sus filas.", "facciones": ["soulblight-gravelords", "nighthaunt", "ossiarch-bonereapers", "flesh-eater-courts"]},
           {"id": "sw2", "titulo": "El equilibrio roto", "fecha": "Era de Sigmar",
            "texto": "Todos los bandos se ven forzados a elegir: dejar que la muerte lo devore todo, o luchar incluso junto a enemigos de ayer.", "facciones": ["stormcast-eternals", "soulblight-gravelords"]}]},
        {"id": "skaventide", "nombre": "Skaventide (la era actual)", "periodo": "Desde ~2024",
         "color": "#2ecc71", "resumen": "La horda del Gran Cornudo emerge de todas las grietas: los reinos se arrastran bajo la marea skaven.",
         "eventos": [
           {"id": "sk1", "titulo": "La Llaga Gnawing", "fecha": "Actualidad",
            "texto": "Una corrupción skaven se extiende por todos los reinos a la vez, pudriendo ciudades, campos y mentes.", "facciones": ["skaven"]},
           {"id": "sk2", "titulo": "Los Trece Clanes", "fecha": "Actualidad",
            "texto": "Los grandes clanes lanzan ofensivas coordinadas: los reinos, ya agotados, se tambalean.", "facciones": ["skaven"]}]}
      ]
    }
  ]
}

# ============ Escribir archivos ============
for name, data in [("universes.json", universes), ("other-games.json", other_games),
                   ("quiz.json", quiz), ("glossary.json", glossary), ("timeline.json", timeline)]:
    (DATA / name).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"  ✓ data/{name}")

print("\nUpgrade 3 aplicado: universos, juegos, quiz, glosario y cronología completos.")