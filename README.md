# Guía del Neófito de Warhammer

Web hecha con Flask para introducirse en Warhammer 40.000 y Age of Sigmar: facciones con filtros, libros y rutas de lectura, quiz «¿qué facción va contigo?», cronología, glosario, guía para empezar y sección de Kill Team.

Proyecto fan no oficial. Warhammer es propiedad de Games Workshop Ltd.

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

## Tests

```powershell
python -m pytest
ruff check .
```

Los tests usan la configuración `testing`, con una base de datos en memoria: no tocan `instance/`.

## Estructura

| Ruta | Contenido |
|---|---|
| `app/blueprints/` | Rutas por sección (facciones, libros, quiz, cronología, glosario, empezar, kill-team, universos, contacto) |
| `app/data_loader.py` | Carga de los JSON con caché, filtros y cálculo del quiz |
| `app/facets.py` | Contadores del buscador por facetas |
| `data/*.json` | Todo el contenido de la guía |
| `instance/` | SQLite con los mensajes del formulario de contacto (no se sube a git) |
| `scripts/` | Scripts de migración de datos ya aplicados (histórico) |
