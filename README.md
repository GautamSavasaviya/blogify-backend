# Blogify Backend

A robust Django backend project with Celery, Redis, PostgreSQL, and Docker support. This setup is ideal for local development and production-ready deployments.

---

## Features
- Django 5.2+ project structure
- PostgreSQL database
- Redis for caching and Celery broker
- Celery for background tasks (worker & beat)
- Flower for Celery monitoring
- Docker Compose for easy orchestration
- Pre-configured for local development

---

## Quick Start

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd <project-folder>
```

### 2. Environment Variables
Copy and edit the `.env` file as needed:
```bash
cp .env .env.local
```

- Default values are provided for local development.
- **Never commit secrets to version control!**

### 3. Build & Start Services
Ensure Docker and Docker Compose are installed, then run:
```bash
docker-compose up --build
```

This will start:
- Django backend (http://localhost:8000)
- PostgreSQL (localhost:5433)
- Redis (localhost:6379)
- Celery worker & beat
- Flower dashboard (http://localhost:5555, default login: `admin:admin`)

### 4. Run Migrations & Collect Static Files
Handled automatically by the backend entrypoint script.

---

## Project Structure
```
config/           # Django project config (settings, celery, urls)
core/             # Main Django app (models, views, etc.)
docker/           # Entrypoint scripts for backend/worker
requirements/     # Python requirements (base, local)
static/, media/   # Static & media files
logs/             # Log files (gitignored)
```

---

## Useful Commands

### Django Management
```bash
docker-compose exec backend python manage.py migrate
# Create superuser
docker-compose exec backend python manage.py createsuperuser
```

### Celery
```bash
# Worker (auto-started)
docker-compose logs -f celery
# Beat (auto-started)
docker-compose logs -f celery-beat
```

### Flower Dashboard
- Access: [http://localhost:5555](http://localhost:5555)
- Default login: `admin:admin` (see `.env`)

---

## Development Notes
- Code style: [Black](https://black.readthedocs.io/), [isort](https://pycqa.github.io/isort/), [flake8](https://flake8.pycqa.org/)
- Commit conventions: See [COMMIT_CONVENTIONS.md](COMMIT_CONVENTIONS.md)
- Static/media files are mounted as Docker volumes for persistence
- All environment config is in `.env`

---

## Troubleshooting
- **Database/Redis not ready?** Entrypoint scripts wait for services before starting.
- **Port conflicts?** Change ports in `docker-compose.yml` as needed.
- **Add new dependencies?** Edit `requirements/base.txt` or `requirements/local.txt` and rebuild.

---

## License
MIT (or your license here)

---

## Credits
- [Django](https://www.djangoproject.com/)
- [Celery](https://docs.celeryq.dev/)
- [Flower](https://flower.readthedocs.io/)
- [Docker](https://www.docker.com/)
