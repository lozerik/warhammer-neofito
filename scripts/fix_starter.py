"""Regenera data/starter-guide.json con contenido validado.
Uso: python scripts/fix_starter.py
"""
import json
from pathlib import Path

CONTENT = '''
{
  "version": "2026.10",
  "titulo": "Tu plan para empezar en Warhammer",
  "intro": "Responde según tu situación real. Las preguntas se adaptan: si ya tienes miniaturas o solo te interesan los videojuegos, te saltamos lo que no necesitas. Al final recibes un plan personalizado de 30 días.",
  "nodos": {
    "exp": {"texto": "¿Cuánta experiencia tienes con el hobby de miniaturas?", "opciones": [
      {"texto": "Ninguna: es mi primer contacto", "valor": "nunca", "next": "interes"},
      {"texto": "Algo: pinté o jugué alguna vez", "valor": "algo", "next": "interes"},
      {"texto": "Veterano: vuelvo al hobby tras un tiempo", "valor": "veterano", "next": "formato_vet"}]},
    "interes": {"texto": "¿Qué es lo que más te atrae de Warhammer?", "opciones": [
      {"texto": "El lore: leer y empaparme del universo", "valor": "lore", "next": "universo"},
      {"texto": "Coleccionar y exponer miniaturas", "valor": "coleccionar", "next": "universo"},
      {"texto": "Pintar: el modelismo es lo mío", "valor": "pintar", "next": "pintura"},
      {"texto": "Jugar partidas en mesa", "valor": "jugar", "next": "universo"},
      {"texto": "Los videojuegos: quiero profundizar ahí", "valor": "videojuegos", "next": "vj"}]},
    "vj": {"texto": "¿Te planteas dar el salto a las miniaturas físicas?", "opciones": [
      {"texto": "Sí: quiero acabar teniendo miniaturas", "valor": "si", "set": {"interes": "jugar"}, "next": "universo"},
      {"texto": "No: por ahora solo videojuegos y lore", "valor": "no", "next": "RESULT"}]},
    "pintura": {"texto": "¿Qué nivel tienes pintando?", "opciones": [
      {"texto": "Ninguno: nunca he pintado una mini", "valor": "ninguna", "next": "universo"},
      {"texto": "Básico: pinceladas y lavaduras", "valor": "basica", "next": "universo"},
      {"texto": "Avanzado: capas, luces y efectos", "valor": "avanzada", "next": "universo"}]},
    "formato_vet": {"texto": "Como veterano, ¿qué buscas ahora?", "opciones": [
      {"texto": "Volver a competir / jugar serio", "valor": "competitivo", "set": {"interes": "jugar"}, "next": "universo"},
      {"texto": "Campañas narrativas y trasfondo", "valor": "narrativo", "set": {"interes": "lore"}, "next": "universo"},
      {"texto": "Pintar y coleccionar con calma", "valor": "pintura", "set": {"interes": "pintar"}, "next": "universo"}]},
    "universo": {"texto": "¿Qué universo te llama más?", "opciones": [
      {"texto": "Warhammer 40,000 (sci-fi oscura)", "valor": "40k", "next": "ROUTE:post_universo"},
      {"texto": "Age of Sigmar (fantasía épica)", "valor": "aos", "next": "ROUTE:post_universo"},
      {"texto": "Me da igual: sorpréndeme", "valor": "cualquiera", "next": "ROUTE:post_universo"}]},
    "social": {"texto": "¿Prefieres jugar solo o acompañado?", "opciones": [
      {"texto": "Solo: modo solitario o contra mí mismo", "valor": "solo", "next": "tienda"},
      {"texto": "En grupo: club o amigos", "valor": "grupo", "next": "tienda"},
      {"texto": "Ambos según el día", "valor": "ambos", "next": "tienda"}]},
    "tienda": {"texto": "¿Tienes una tienda o club de Warhammer cerca?", "opciones": [
      {"texto": "Sí: puedo ir físicamente", "valor": "si", "next": "tiempo"},
      {"texto": "No: todo online", "valor": "no", "next": "tiempo"}]},
    "tiempo": {"texto": "¿Cuánto tiempo podrás dedicarle a la semana?", "opciones": [
      {"texto": "Poco: menos de 2 horas", "valor": "poco", "next": "presupuesto"},
      {"texto": "Medio: 2 a 5 horas", "valor": "medio", "next": "presupuesto"},
      {"texto": "Mucho: más de 5 horas", "valor": "mucho", "next": "presupuesto"}]},
    "presupuesto": {"texto": "¿Presupuesto inicial aproximado?", "opciones": [
      {"texto": "Ajustado: menos de 60 €", "valor": "bajo", "next": "ROUTE:post_presupuesto"},
      {"texto": "Medio: 60 a 150 €", "valor": "medio", "next": "ROUTE:post_presupuesto"},
      {"texto": "Alto: 150 a 300 €", "valor": "alto", "next": "ROUTE:post_presupuesto"},
      {"texto": "Sin límite: más de 300 €", "valor": "muyalto", "next": "ROUTE:post_presupuesto"}]},
    "espacio": {"texto": "¿De cuánto espacio dispones en casa?", "opciones": [
      {"texto": "Una mesa pequeña o escritorio", "valor": "pequena", "next": "ROUTE:post_espacio"},
      {"texto": "Una mesa mediana (comedor)", "valor": "media", "next": "ROUTE:post_espacio"},
      {"texto": "Una sala o rincón dedicado", "valor": "grande", "next": "ROUTE:post_espacio"}]},
    "reglas": {"texto": "¿Cuánta complejidad de reglas toleras?", "opciones": [
      {"texto": "Poca: quiero algo ágil", "valor": "baja", "next": "RESULT"},
      {"texto": "Media: un punto de profundidad", "valor": "media", "next": "RESULT"},
      {"texto": "Alta: me gustan los sistemas densos", "valor": "alta", "next": "RESULT"}]}
  },
  "rutas": {
    "post_universo": {"lore": "tiempo", "pintar": "presupuesto", "coleccionar": "presupuesto", "jugar": "social", "videojuegos": "RESULT"},
    "post_presupuesto": {"lore": "RESULT", "pintar": "RESULT", "coleccionar": "espacio", "jugar": "espacio", "videojuegos": "RESULT"},
    "post_espacio": {"jugar": "reglas", "coleccionar": "RESULT", "lore": "RESULT", "pintar": "RESULT"}
  },
  "reglas_formato": [
    {"cond": {"interes": ["videojuegos"]}, "formato": "solo_videojuegos"},
    {"cond": {"interes": ["lore"]}, "formato": "solo_libros"},
    {"cond": {"exp": ["veterano"], "formato_vet": ["competitivo"]}, "formato": "combatpatrol"},
    {"cond": {"interes": ["pintar"], "presupuesto": ["bajo", "medio"]}, "formato": "killteam"},
    {"cond": {"interes": ["pintar"]}, "formato": "combatpatrol"},
    {"cond": {"presupuesto": ["bajo"]}, "formato": "killteam"},
    {"cond": {"espacio": ["pequena"]}, "formato": "killteam"},
    {"cond": {"universo": ["aos"], "social": ["grupo", "ambos"]}, "formato": "skaventide"},
    {"cond": {"reglas": ["baja"]}, "formato": "killteam"},
    {"cond": {}, "formato": "combatpatrol"}
  ],
  "formatos": {
    "killteam": {"nombre": "Kill Team", "descripcion": "Escaramuzas con un comando de ~10 agentes. La puerta de entrada más barata y rápida.",
      "producto": "Un comando oficial de Kill Team", "coste": "56-66 €", "coste_alt": "~40 €", "alt": "comando de segunda mano o caja de inicio usada",
      "minis": "~10", "espacio": "mesa pequeña", "tiempo": "partidas de 45-60 min", "url": "/kill-team/", "etiqueta": "Ver guía de Kill Team"},
    "combatpatrol": {"nombre": "Combat Patrol / Vanguard", "descripcion": "Caja de ejército listo para jugar de tu facción. El siguiente paso natural tras Kill Team.",
      "producto": "Combat Patrol (40K) o caja Vanguard (AoS) de tu facción", "coste": "~135 €", "coste_alt": "~90 €", "alt": "patrulla de segunda mano",
      "minis": "15-25", "espacio": "mesa mediana", "tiempo": "partidas de 1-2 h", "url": "/facciones/", "etiqueta": "Elige tu facción"},
    "skaventide": {"nombre": "Caja Skaventide (2 ejércitos)", "descripcion": "Una caja con dos fuerzas enfrentadas (Stormcast y Skaven). Ideal para jugar en pareja desde el día uno.",
      "producto": "Caja Skaventide", "coste": "~150 €", "coste_alt": "~110 €", "alt": "caja de inicio AoS usada",
      "minis": "30+", "espacio": "mesa mediana", "tiempo": "partidas de 1-2 h", "url": "/facciones/?universo=aos", "etiqueta": "Explora facciones AoS"},
    "solo_libros": {"nombre": "Ruta de lectura", "descripcion": "Empieza por el lore sin miniaturas. Novelas autocontenidas que te enganchan al universo.",
      "producto": "Primera novela recomendada", "coste": "10-15 €", "coste_alt": "8 €", "alt": "edición digital o biblioteca",
      "minis": "0", "espacio": "ninguno", "tiempo": "lectura a tu ritmo", "url": "/libros/", "etiqueta": "Ver biblioteca"},
    "solo_videojuegos": {"nombre": "Ruta de videojuegos", "descripcion": "Profundiza en el lore a través de videojuegos y contenido audiovisual, sin miniaturas por ahora.",
      "producto": "Un videojuego de Warhammer", "coste": "30-60 €", "coste_alt": "0 €", "alt": "versiones en oferta o Game Pass",
      "minis": "0", "espacio": "ninguno", "tiempo": "a tu ritmo", "url": "/universos/", "etiqueta": "Explora los universos"}
  },
  "media_por_universo": {
    "40k": {"libro_slug": "eisenhorn-xenos", "libro": "Eisenhorn: Xenos (Dan Abnett)", "vj": "Warhammer 40,000: Space Marine 2", "av": "Warhammer+ o el canal oficial de Warhammer TV"},
    "aos": {"libro_slug": "soul-wars", "libro": "Soul Wars (Josh Reynolds)", "vj": "Total War: Warhammer III", "av": "Warhammer+ (cámaras de Sigmar)"},
    "cualquiera": {"libro_slug": "eisenhorn-xenos", "libro": "Eisenhorn: Xenos (Dan Abnett)", "vj": "Warhammer 40,000: Space Marine 2", "av": "Warhammer+ o Warhammer TV"}
  },
  "faccion_sugerida": {
    "40k": {"jugar": "space-marines", "pintar": "necrones", "coleccionar": "space-marines", "lore": "inquisicion", "videojuegos": "space-marines"},
    "aos": {"jugar": "stormcast-eternals", "pintar": "nighthaunt", "coleccionar": "stormcast-eternals", "lore": "skaven", "videojuegos": "stormcast-eternals"}
  },
  "plan30": [
    {"semana": 1, "titulo": "Semana 1 — Compra y montaje", "hitos": ["Haz tu primera compra: {producto}.", "Monta las miniaturas sin pegamento primero para probar el ajuste.", "Lee el primer capítulo de {libro} o instala {vj}."]},
    {"semana": 2, "titulo": "Semana 2 — Primera capa de pintura", "hitos": ["Imprima y da la capa base a tu primera mini.", "Aplica una lavadura para sacar volumen rápido.", "Sigue con {libro} o unas horas de {vj}."]},
    {"semana": 3, "titulo": "Semana 3 — Termina tu primera mini", "hitos": ["Luces y detalles: termina tu primera miniatura completa.", "Prepara el terreno o mesa mínima para jugar.", "Consulta la ficha de tu facción sugerida."]},
    {"semana": 4, "titulo": "Semana 4 — Primera partida o cierre de ciclo", "hitos": ["Juega tu primera partida (o termina el primer libro/juego).", "Decide si amplías con una segunda caja.", "Comparte tu progreso con la comunidad."]}
  ],
  "notas_interes": {
    "lore": "Como te mueve el lore, prioriza la ruta de lectura y usa los videojuegos como complemento narrativo.",
    "pintar": "Como lo tuyo es pintar, elige esquemas sencillos al principio y sube dificultad mini a mini.",
    "jugar": "Como quieres jugar, busca club o tienda pronto: la primera partida real acelera todo.",
    "coleccionar": "Como coleccionas, cuida la exposición: peanas decoradas y vitrina desde el inicio.",
    "videojuegos": "Como vienes de videojuegos, usa el lore del juego como puerta y salta a miniaturas cuando te pique."
  }
}
'''

dest = Path(__file__).resolve().parent.parent / "data" / "starter-guide.json"
data = json.loads(CONTENT)  # valida ANTES de escribir; si falla, verás el error aquí
dest.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"OK: starter-guide.json escrito y validado ({len(data['nodos'])} nodos, {len(data['formatos'])} formatos).")