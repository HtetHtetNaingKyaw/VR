# MSME Virtual Showroom

Final-year project: a dynamic, customizable 3D virtual showroom generation system for MSMEs.

**Stack:** Django 5.2 · SQLite · Tailwind CSS 4 · Three.js (next phase) · Blender / GLB assets (next phase)

## Quick start (Windows)

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements/base.txt

copy .env.example .env
# edit .env and set a real DJANGO_SECRET_KEY

python manage.py migrate
npm install
npm run build:css
python manage.py runserver
```

Open http://127.0.0.1:8000/ for the homepage and http://127.0.0.1:8000/admin/ for Django admin.
Create an admin user with `python manage.py createsuperuser`.

## Development loop

Tailwind scans `templates/` and `apps/`. Rebuild the stylesheet after changing classes:

```bash
npm run build:css     # one-off, minified
npm run watch:css     # rebuild on change (second terminal)
```

Django's dev server serves `static/` and `media/` automatically only while `DEBUG=True`.

## Checks

```bash
python manage.py check
python manage.py test
```

## Layout

| Path | Purpose |
|---|---|
| `config/` | Django project settings and root URLs |
| `apps/showrooms/` | Showroom domain app (homepage now; models next) |
| `templates/` | Project-wide Django templates |
| `static/css/src/` | Tailwind source (`input.css`) |
| `static/css/dist/` | Built Tailwind output loaded by templates |
| `static/js/showroom/` | Three.js viewer modules (next phase) |
| `static/vendor/three/` | Pinned local Three.js files (next phase) |
| `media/` | Uploaded GLB templates and product images (gitignored) |
| `requirements/` | Runtime and development Python dependencies |
| `package.json` | Tailwind build scripts only |

## Environment

Settings are read from `.env` via `django-environ`:

| Variable | Default |
|---|---|
| `DJANGO_SECRET_KEY` | insecure development fallback |
| `DJANGO_DEBUG` | `True` |
| `DJANGO_ALLOWED_HOSTS` | `localhost,127.0.0.1` |

SQLite (`db.sqlite3`) is used for development. Keep the schema portable so it can move to PostgreSQL later.

## Roadmap

1. **Done:** project skeleton, static/templates/media config, SQLite, Tailwind homepage.
2. Catalog models and Django admin (`Category`, `Product`, `Business`).
3. Blender template + GLB export pipeline + Three.js proof of concept.
4. Dynamic showroom generation and customization.
5. Products, hotspots, permissions, testing, and deployment.
