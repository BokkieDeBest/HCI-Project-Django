# FixMyCity (Django scaffold)

Community service delivery reporting: `community_app` (landing, auth, dashboard) and `reports_app` (models, public feed, submit, detail, upvotes). Stack: Django 5, WhiteNoise, Gunicorn, `dj-database-url` (SQLite locally, Postgres via `DATABASE_URL`).

## Local development (Windows / macOS / Linux)

```text
cd HCI-Project-Django
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # Unix
pip install -r requirements.txt
copy .env.example .env          # optional; defaults work for DEBUG=True
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000 — admin at `/admin/`.

**Note:** Gunicorn targets Linux production. On Windows, use `runserver` for development.

## Docker (Postgres + Gunicorn)

Requires [Docker](https://docs.docker.com/get-docker/) and Docker Compose.

```text
cd HCI-Project-Django
set DJANGO_SECRET_KEY=your-long-random-secret   # PowerShell: $env:DJANGO_SECRET_KEY="..."
docker compose up --build
```

App: http://localhost:8000 — database is Postgres in the `db` service, data in volume `pgdata`.

## Deploy (generic checklist)

1. **Host:** Any Linux container host (Fly.io, Railway, Render, Google Cloud Run, AWS ECS, a VPS with Docker).
2. **Environment variables** (see `.env.example`):
   - `DJANGO_SECRET_KEY` — long random string, unique per environment.
   - `DJANGO_DEBUG=False`
   - `DJANGO_ALLOWED_HOSTS` — comma-separated hostnames (no spaces).
   - `DJANGO_CSRF_TRUSTED_ORIGINS` — `https://your.domain` (comma-separated if several).
   - `DATABASE_URL` — Postgres URL from the provider (omit for SQLite only if the platform supports persistent disk; containers usually need Postgres).
3. **Release command** (after install + `collectstatic`): `python manage.py migrate --noinput`.
4. **Process:** `gunicorn --bind 0.0.0.0:$PORT fixmycity.wsgi:application` — use the host’s required port (many PaaS set `PORT`).

### Render (example)

1. Create a **PostgreSQL** instance; copy **Internal Database URL**.
2. Create a **Web Service** from this repo, runtime Python.
3. **Build command:** `pip install -r requirements.txt && python manage.py collectstatic --noinput`
4. **Start command:** `python manage.py migrate --noinput && gunicorn --bind 0.0.0.0:$PORT fixmycity.wsgi:application`
5. In **Environment**, add the variables above and set `DATABASE_URL` to the Postgres URL.

### Fly.io (example)

```text
fly launch
fly secrets set DJANGO_SECRET_KEY=... DJANGO_DEBUG=False DJANGO_ALLOWED_HOSTS=your-app.fly.dev DJANGO_CSRF_TRUSTED_ORIGINS=https://your-app.fly.dev DATABASE_URL=postgres://...
fly postgres attach ...
fly deploy
```

Adjust attach and `DATABASE_URL` per Fly’s Postgres docs.

## URL map

| Path | App | Purpose |
|------|-----|--------|
| `/` | `community_app` | Landing |
| `/dashboard/` | `community_app` | Resident dashboard (login required) |
| `/accounts/register/`, `/accounts/login/`, `/accounts/logout/` | `community_app` | Auth |
| `/reports/` | `reports_app` | Public feed |
| `/reports/submit/` | `reports_app` | New report (login required) |
| `/reports/confirm/<ref>/` | `reports_app` | Confirmation + reference number |
| `/reports/<id>/` | `reports_app` | Issue detail + progress steps |
| `/admin/` | Django | Staff / municipality (superuser) |

Push notifications and granular timelines are not wired yet; status changes can be done in Django admin on the `Report` model.
