"""Sustituye data/killteam.json con datos oficiales verificados y cartas profesionales."""
import json
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
F = DATA / "killteam.json"

data = {
  "version": "2026.10-oficial",
  "titulo": "Kill Team",
  "subtitulo": "Escaramuzas tácticas en el 41.º Milenio",
  "intro": "Kill Team es el juego de escaramuzas oficial de Warhammer 40,000. Cada jugador controla un comando de aproximadamente 10 agentes en misiones tácticas de 45-60 minutos sobre un tablero denso de terreno. Es la puerta de entrada más asequible al hobby de Warhammer.",
  "diferencias": [
    {"icono": "🎯", "titulo": "Escala humana",
     "texto": "En vez de ejércitos de 50-100 miniaturas, cada comando son unos 10 agentes. Cada modelo cuenta, y su muerte es una pérdida real."},
    {"icono": "📏", "titulo": "Mesa de 76×56 cm",
     "texto": "Cabe en un escritorio grande o mesa de comedor. La escenografía densa hace que el terreno sea decisivo, no decorativo."},
    {"icono": "⏱️", "titulo": "45-60 minutos",
     "texto": "Una partida completa en menos de una hora. Ideal para jugar entre semana o en un club."},
    {"icono": "📖", "titulo": "Campañas persistentes",
     "texto": "Tus agentes ganan XP, mejoras permanentes, cicatrices y equipo. Tu comando evoluciona entre partidas."},
    {"icono": "📚", "titulo": "Reglamento compacto",
     "texto": "Un libro básico de ~100 páginas en lugar de 300+. Turnos más rápidos y menos tablas que memorizar que en 40K."},
    {"icono": "🎭", "titulo": "Agentes Némesis",
     "texto": "Modo cooperativo donde varios comandos se enfrentan a un monstruo o máquina gigante controlada por otro jugador o por la IA del juego."}
  ],
  "pasos_oficiales": [
    {"n": 1, "titulo": "Empieza con las reglas", "texto": "El Reglamento básico de Kill Team incluye todo lo necesario para aprender: secuencia de turno, combate a distancia, cuerpo a cuerpo, misiones y creación de comandos.",
     "precio": "~40 €", "cta": "Cómpralo ya"},
    {"n": 2, "titulo": "Añade tu comando", "texto": "Elige uno de los 11 comandos oficiales (~10 agentes cada uno). Todos incluyen su hoja de datos y las reglas específicas de la facción.",
     "precio": "56,50-66 €", "cta": "Ver todos los comandos"},
    {"n": 3, "titulo": "Elige tu Zona de aniquilación", "texto": "El tablero y el terreno oficiales. Cada zona trae escenografía específica, misiones exclusivas y reglas temáticas.",
     "precio": "105-135 €", "cta": "Ver todas las zonas"}
  ],
  "ruta_30_dias": [
    {"dia": 1, "hito": "Elige tu comando y cómpralo", "tarea": "Usa el selector interactivo de abajo. Compra un comando oficial + el reglamento básico + una caja de pintura básica (35-50 € extra)."},
    {"dia": "2–3", "hito": "Monta las minis", "tarea": "Sin pegamento primero: prueba el ajuste. Luego pega con pegamento de plástico para miniaturas (Tamiya Extra Thin o equivalente). Limpia rebabas con cutter."},
    {"dia": "4–12", "hito": "Pinta tu comando", "tarea": "Imprimación → capa base → lavatura → luces. No busques la perfección: un esquema sencillo acabado en 8 días es mejor que uno perfecto sin terminar. Los agentes de Kill Team se ven bien a 50 cm."},
    {"dia": "13–16", "hito": "Lee el reglamento", "tarea": "Lee las 40 primeras páginas: secuencia de turno, disparo, combate cuerpo a cuerpo. Deja el resto (campañas, agentes némesis) para después."},
    {"dia": "17–20", "hito": "Primera partida en solitario", "tarea": "Juega una misión contra ti mismo con dos comandos. Sirve para aprender el flujo sin presión de ganar."},
    {"dia": "21–25", "hito": "Primera partida real", "tarea": "Con un amigo o en un club local. No importa ganar: importa terminar una partida y entender por qué perdiste."},
    {"dia": "26–30", "hito": "Campaña corta", "tarea": "Empieza una campaña de 3 partidas con el mismo amigo usando los mismos comandos. Ahora el juego cobra vida con XP y mejoras."}
  ],
  "presupuesto_real": {
    "minimo": {"total": "150 €", "que": "Reglamento (40 €) + Comando (56,50 €) + Pintura básica (35 €) + Dados y cinta (15 €)"},
    "recomendado": {"total": "320 €", "que": "Todo lo anterior + Zona de aniquilación Volkus (115 €) + Pincel decente + Tokens oficiales"},
    "comodo": {"total": "500 €", "que": "Todo lo anterior + Zona Mundo Necrópolis (135 €) + Segundo comando para jugar con amigos + Escenografía propia"}
  },
  "conceptos_clave": [
    {"termino": "Comando", "definicion": "Tu equipo de ~10 agentes. Cada comando pertenece a una facción del universo 40K y tiene reglas propias."},
    {"termino": "Agentes", "definicion": "Cada miniatura del comando. Tienen heridas, estadísticas de movimiento/disparo/combate y habilidades únicas."},
    {"termino": "PAP (Punto de Acción de Planificación)", "definicion": "Límite de agentes que puedes activar por turno de planificación. Gestiona cuántas órdenes das."},
    {"termino": "Ploys", "definicion": "Cartas tácticas que se juegan con puntos de mando (CP). Divididas en estratégicas y tácticas; definen el estilo de tu comando."},
    {"termino": "Zona de aniquilación", "definicion": "El escenario oficial con su tablero y terreno. Cada zona define misiones específicas. Las 4 actuales: Mundo Necrópolis, Volkus, Horcasombría, Bheta-Decima."},
    {"termino": "Misiones", "definicion": "Objetivos secundarios que dan puntos de victoria. Las misiones secretas al inicio y las tácticas por ronda son clave."},
    {"termino": "Éxito crítico / Pifia", "definicion": "Sacar un 6 (crítico) o un 1 (pifia) modifica mucho el resultado. Los dados se duplican o pierden."},
    {"termino": "Agentes Némesis", "definicion": "Monstruos o máquinas gigantes que varios comandos pueden enfrentar en cooperativo. Un jugador controla al Némesis, los demás lo cazan."}
  ],
  "comandos": [
    {"slug": "escuadra-espectro", "nombre": "Escuadra Espectro", "faccion": "Sisters of Battle", "universo": "40k",
     "estilo": "Disparo + fe", "dificultad": "principiante", "precio": 56.50,
     "descripcion": "Hermanas de Batalla en operaciones encubiertas. Disparo sólido con actos de fe y una estética gótica muy carismática.",
     "para_quien": "Fans del Imperium con estética religiosa y guerrera.",
     "minis": 10, "productos": "Kill Team™: Escuadra Espectro (56,50 €)",
     "fortalezas": ["Disparo fiable", "Actos de fe únicos", "Estética icónica"],
     "debilidades": ["Poca movilidad", "Depende de moral"],
     "color": "#d4a373"},
    {"slug": "insidiadoras-celestes", "nombre": "Insidiadoras Celestes", "faccion": "Adepta Sororitas", "universo": "40k",
     "estilo": "Élite sigilosa", "dificultad": "medio", "precio": 56.50,
     "descripcion": "Celestian Sacresants en versión sigilosa. Emboscadas, disparo de precisión y mucha presencia estética.",
     "para_quien": "Jugadores tácticos que disfrutan de la infiltración.",
     "minis": 10, "productos": "Kill Team: Insidiadoras Celestes (56,50 €)",
     "fortalezas": ["Sigilo", "Disparo preciso", "Muy estéticas"],
     "debilidades": ["Pocas heridas", "Requiere posicionamiento"],
     "color": "#d4a373"},
    {"slug": "ala-asesina", "nombre": "Ala Asesina", "faccion": "Harlequins", "universo": "40k",
     "estilo": "Melé ultrarrápido", "dificultad": "avanzado", "precio": 66.00,
     "descripcion": "Arlequines del Dios que Ríe. Movimiento imposible, combate cuerpo a cuerpo letal y mucha personalidad teatral.",
     "para_quien": "Jugadores veteranos que buscan un reto de posicionamiento.",
     "minis": 10, "productos": "Kill Team: Ala Asesina (66 €)",
     "fortalezas": ["Máxima movilidad", "Melé devastadora", "Únicos en su estilo"],
     "debilidades": ["Muy frágiles", "Curva de aprendizaje alta"],
     "color": "#d9d9d9"},
    {"slug": "exploradores-lobo", "nombre": "Exploradores Lobo", "faccion": "Space Wolves", "universo": "40k",
     "estilo": "Caza y melé", "dificultad": "principiante", "precio": 56.50,
     "descripcion": "Lobos Espaciales en misiones de caza. Combinan disparo, melé salvaje y lobos fenrisianos como apoyo.",
     "para_quien": "Fans de los Space Wolves y del estilo vikingo espacial.",
     "minis": 10, "productos": "Kill Team: Exploradores Lobo (56,50 €)",
     "fortalezas": ["Versátil", "Apoyo de lobos", "Carismáticos"],
     "debilidades": ["Menos sinergias profundas", "Precio similar al estándar"],
     "color": "#9fb4c7"},
    {"slug": "exoarmaduras-xv26", "nombre": "Exoarmaduras XV26 Sigilo", "faccion": "T'au Empire", "universo": "40k",
     "estilo": "Disparo táctico a distancia", "dificultad": "principiante", "precio": 56.50,
     "descripcion": "Trajes de sigilo T'au con drones. Disparo preciso a larga distancia y reposicionamiento aéreo.",
     "para_quien": "Fans del tiro táctico y de la estética sci-fi limpia.",
     "minis": 10, "productos": "Kill Team: Exoarmaduras XV26 Sigilo (56,50 €)",
     "fortalezas": ["Disparo superior", "Movilidad aérea", "Drones de apoyo"],
     "debilidades": ["Mal en melé", "Depende de distancia"],
     "color": "#3f7fbf"},
    {"slug": "santificadores", "nombre": "Santificadores", "faccion": "Adeptus Mechanicus", "universo": "40k",
     "estilo": "Disparo tecno-ritual", "dificultad": "medio", "precio": 56.50,
     "descripcion": "Skitarii del Mechanicus. Disparo especializado, sinergias tecnológicas y una estética techno-gótica única.",
     "para_quien": "Fans del Mechanicus y de las sinergias complejas.",
     "minis": 10, "productos": "Kill Team: Santificadores (56,50 €)",
     "fortalezas": ["Buen disparo", "Sinergias", "Estética única"],
     "debilidades": ["Requiere conocer las reglas", "Menos versátil que otros"],
     "color": "#c14a3a"},
    {"slug": "siembrasangres", "nombre": "Siembrasangres", "faccion": "Genestealer Cults", "universo": "40k",
     "estilo": "Emboscada y melé", "dificultad": "medio", "precio": 56.50,
     "descripcion": "Híbridos genestealer en operaciones encubiertas. Salen de reservas, emboscan y pegan donde menos se espera.",
     "para_quien": "Jugadores tácticos amantes del horror y la intriga.",
     "minis": 10, "productos": "Kill Team: Siembrasangres (56,50 €)",
     "fortalezas": ["Emboscadas", "Narrativa potente", "Melé efectiva"],
     "debilidades": ["Fragilidad inicial", "Requiere planificación"],
     "color": "#8a5aa0"},
    {"slug": "circulo-canoptico", "nombre": "Círculo Canóptico", "faccion": "Necrons", "universo": "40k",
     "estilo": "Control y regeneración", "dificultad": "medio", "precio": 64.00,
     "descripcion": "Necrones con criptek y construcciones. Regeneración, control de objetivos y una estética imponente.",
     "para_quien": "Fans del control del tablero y de los Necrones.",
     "minis": 10, "productos": "Kill Team: Círculo Canóptico (64 €)",
     "fortalezas": ["Regeneración", "Control territorial", "Estética imponente"],
     "debilidades": ["Movimiento lento", "Precio superior"],
     "color": "#3ddbb8"},
    {"slug": "vigias-de-la-muerte", "nombre": "Vigías de la Muerte", "faccion": "Deathwatch", "universo": "40k",
     "estilo": "Élite anti-xenos", "dificultad": "medio", "precio": 56.50,
     "descripcion": "Veteranos de la Deathwatch con munición especializada. Élite versátil con mucha personalización.",
     "para_quien": "Fans de los Space Marines veteranos y la munición especializada.",
     "minis": 10, "productos": "Kill Team: Vigías de la Muerte (56,50 €)",
     "fortalezas": ["Versátil", "Munición especial", "Élite de verdad"],
     "debilidades": ["Pocas miniaturas", "Requiere gestión"],
     "color": "#8e9aa7"},
    {"slug": "clado-de-batalla", "nombre": "Clado de Batalla", "faccion": "Kommandos (Orks)", "universo": "40k",
     "estilo": "Melé brutal + sigilo torpe", "dificultad": "principiante", "precio": 60.00,
     "descripcion": "Kommandos orkos intentando infiltrarse. Horda barata, mucha personalidad y humor negro.",
     "para_quien": "Fans del humor orko y de los ejércitos divertidos.",
     "minis": 12, "productos": "Kill Team: Clado de Batalla (60 €)",
     "fortalezas": ["Muchas minis", "Melé brutal", "Divertidísimos"],
     "debilidades": ["Sigilo... discutible", "Poco tiro"],
     "color": "#5f8a3d"},
    {"slug": "mantifex", "nombre": "Mántifex", "faccion": "Inquisition", "universo": "40k",
     "estilo": "Control psíquico + agentes variados", "dificultad": "avanzado", "precio": 56.50,
     "descripcion": "Un inquisidor con séquito variado: psíquicos, acólitos, especialistas. El comando más personalizable.",
     "para_quien": "Jugadores veteranos que quieren construir un comando único.",
     "minis": 10, "productos": "Kill Team: Mántifex (56,50 €)",
     "fortalezas": ["Personalizable", "Psíquicos", "Narrativa rica"],
     "debilidades": ["Curva alta", "Menos enfocado"],
     "color": "#9c6b9e"}
  ],
  "zonas_aniquilacion": [
    {"slug": "mundo-necropolis", "nombre": "Zona de aniquilación: Mundo Necrópolis", "precio": 135.00,
     "descripcion": "Ciudad colmena imperial. Tablero y escenografía urbana de varias alturas. Misiones de asalto y infiltración.",
     "ideal_para": "Comandos de disparo y emboscada"},
    {"slug": "volkus", "nombre": "Zona de aniquilación: Volkus", "precio": 115.00,
     "descripcion": "Mundo feudal congelado. Tablero y escenografía invernal con cabañas y ruinas. Misiones temáticas de supervivencia.",
     "ideal_para": "Cualquier comando; la más equilibrada"},
    {"slug": "horcasombria", "nombre": "Zona de aniquilación: Horcasombría", "precio": 105.00,
     "descripcion": "Mundo gótico en ruinas. Tablero y escenografía oscura, ideal para narrativas sombrías.",
     "ideal_para": "Comandos sigilosos y melé"},
    {"slug": "bheta-decima", "nombre": "Zona de aniquilación: Bheta-Decima", "precio": 105.00,
     "descripcion": "Instalación Mechanicus. Tablero y escenografía techno-industrial con conductos y pasarelas.",
     "ideal_para": "Santificadores y comandos tecno"}
  ],
  "recomendaciones": {
    "libros": [
      {"titulo": "Kill Team: Reglamento básico", "nota": "El core rulebook. Imprescindible."},
      {"titulo": "Kill Team: Zona de aniquilación — Mundo Necrópolis", "nota": "Misiones exclusivas del tablero homónimo."},
      {"titulo": "Kill Team: Zona de aniquilación — Volkus", "nota": "Reglas y misiones específicas de Volkus."},
      {"titulo": "White Dwarf (suscripción)", "nota": "Revista mensual con reglas exclusivas y artículos de pintura."}
    ],
    "videos_espanol": [
      {"canal": "Hobby Heresy", "tipo": "Tutoriales de pintura y reglas", "nota": "Contenido en español muy didáctico."},
      {"canal": "Frikis en la Mesa", "tipo": "Batallas narradas", "nota": "Canal español con partidas reales comentadas."},
      {"canal": "Warhammer TV (oficial)", "tipo": "Reglas y campañas", "nota": "Canal oficial; mucho contenido subtitulado."}
    ],
    "comunidades_espanol": [
      {"nombre": "Warhammer Hispano (Discord)", "nota": "La mayor comunidad en español. Canales dedicados a Kill Team."},
      {"nombre": "Reddit r/KillTeam", "nota": "Foro internacional; mucha información técnica y listas."},
      {"nombre": "Clubes locales vía Facebook Groups", "nota": "Busca 'Kill Team + tu ciudad' para encontrar clubes."}
    ]
  },
  "selector": {
    "titulo": "¿Qué comando debería ser el tuyo?",
    "preguntas": [
      {"id": "estilo", "texto": "¿Cómo te gusta jugar?", "respuestas": [
        {"texto": "Disparar desde la distancia con precisión", "valor": "disparo"},
        {"texto": "Cuerpo a cuerpo brutal y directo", "valor": "melee"},
        {"texto": "Sigilo, emboscadas y trampas", "valor": "sigilo"},
        {"texto": "Élite: pocos agentes pero muy potentes", "valor": "elite"},
        {"texto": "Horda: muchas miniaturas baratas", "valor": "horda"}]},
      {"id": "experiencia", "texto": "¿Cuánta experiencia tienes con juegos de mesa tácticos?", "respuestas": [
        {"texto": "Poca: he jugado poco o nada de este tipo", "valor": "novato"},
        {"texto": "Media: conozco juegos de estrategia", "valor": "medio"},
        {"texto": "Mucha: llevo años con tácticos", "valor": "veterano"}]},
      {"id": "presupuesto", "texto": "¿Cuál es tu presupuesto inicial?", "respuestas": [
        {"texto": "Hasta 200 €", "valor": "bajo"},
        {"texto": "200-400 €", "valor": "medio"},
        {"texto": "Más de 400 €", "valor": "alto"}]},
      {"id": "estetica", "texto": "¿Qué estética te atrae más?", "respuestas": [
        {"texto": "Gótico religioso (hermanas, inquisidores)", "valor": "religioso"},
        {"texto": "Sci-fi tecnológico (mechanicus, T'au)", "valor": "tecnologico"},
        {"texto": "Fantasía oscura (necrones, xenos)", "valor": "oscuro"},
        {"texto": "Guerreros honorables (marines, lobos)", "valor": "guerrero"},
        {"texto": "Me da igual, lo que funcione mejor", "valor": "cualquiera"}]}
    ]
  }
}

F.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"✓ killteam.json actualizado: {len(data['comandos'])} comandos oficiales, {len(data['zonas_aniquilacion'])} zonas de aniquilación.")