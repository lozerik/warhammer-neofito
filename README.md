# Guía del Neófito de Warhammer

Web hecha con Flask para introducirse en Warhammer 40.000 y Age of Sigmar: facciones con filtros, libros y rutas de lectura, quiz «¿qué facción va contigo?», cronología, glosario, guía para empezar y sección de Kill Team.

Proyecto fan no oficial. Warhammer es propiedad de Games Workshop Ltd.

## Licencia

El código está bajo licencia MIT, los textos de la guía (`data/*.json`) bajo CC BY-NC-SA 4.0, las fuentes bajo SIL OFL 1.1 y jsPDF bajo MIT. Los detalles y el aviso completo sobre las marcas de Games Workshop están en [LICENSE](LICENSE).

## Puesta en marcha

```powershell
cd warhammer-neofito
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt -r requirements-dev.txt
copy .env.example .env   # y pon una SECRET_KEY propia
python run.py
```

Abre http://127.0.0.1:5000

### Variables de entorno (`.env`)

| Variable | Para qué sirve |
|---|---|
| `SECRET_KEY` | Firma la sesión (protección CSRF del formulario de contacto). Obligatoria en producción. |
| `APP_ENV` | `development` (por defecto), `testing` o `production`. |
| `CONTACT_MAX_PER_HOUR` | Mensajes de contacto aceptados por IP y hora (por defecto 5). |
| `TRUST_PROXY` | Pon `1` si la web va detrás de un proxy inverso, para que el límite use la IP real del visitante. |

## Mensajes de contacto

Los mensajes del formulario se guardan en `instance/neofito.sqlite3`. Para leerlos:

```powershell
flask mensajes             # todos, del más reciente al más antiguo
flask mensajes --ultimos 5  # solo los 5 últimos
```

Para frenar el spam hay un campo trampa (honeypot) y un límite de envíos por IP y hora. La IP no se guarda en claro: se guarda una huella (HMAC con `SECRET_KEY`) que se borra al cabo de una hora.

## Tests

```powershell
python -m pytest
ruff check .
```

Los tests usan la configuración `testing`, con una base de datos en memoria: no tocan `instance/`.

## Contenido del lore

Cada facción de `data/factions.json` tiene un resumen breve (`lore`, que se usa en tarjetas y en la meta descripción), una `historia` de 2–3 párrafos sencillos y unas `fuentes` para contrastarla: el artículo de Lexicanum y la web oficial del juego. Los universos de `data/universes.json` también tienen `historia` y `fuentes`. Los tests comprueban que no falte nada de esto.

Cada libro de `data/books.json` tiene una `sinopsis` de una o dos frases y un `resumen` sin spoilers de 2–3 párrafos: solo la premisa, el tono y desde dónde leerlo, nada de lo que ocurra pasado el planteamiento.

Las fuentes están en inglés porque no hay equivalentes oficiales en español. Si añades una facción, enlaza su artículo de Lexicanum (`wh40k.lexicanum.com` o `ageofsigmar.lexicanum.com`).

## Estructura

| Ruta | Contenido |
|---|---|
| `app/blueprints/` | Rutas por sección (facciones, libros, quiz, cronología, glosario, empezar, kill-team, universos, contacto) |
| `app/data_loader.py` | Carga de los JSON con caché, filtros y cálculo del quiz |
| `app/facets.py` | Contadores del buscador por facetas |
| `data/*.json` | Todo el contenido de la guía |
| `static/fonts/` | Fuentes Cinzel e Inter alojadas en local (licencia SIL OFL 1.1), sin llamadas a Google Fonts |
| `static/fonts/pdf/` | Las mismas fuentes en TTF estático, para incrustarlas en el PDF del plan de "Cómo empezar" (jsPDF no admite woff2) |
| `static/js/plan-pdf.js` | PDF temático del plan: pergamino, fecha imperial en 40K o juramento de Azyrheim en AoS, y sello de lacre |
| `static/js/vendor/` | jsPDF 2.5.1 (MIT) alojado en local, sin CDN; se carga solo al pulsar «Descargar PDF». Copia del paquete npm sin el comentario `sourceMappingURL` |
| `instance/` | SQLite con los mensajes del formulario de contacto (no se sube a git) |
