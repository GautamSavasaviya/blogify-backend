FROM python:3.12-slim AS base

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1
    

WORKDIR /app

# =========================
# Builder
# =========================
FROM base AS builder

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements/base.txt requirements/local.txt /requirements/

RUN pip install --upgrade pip && \
    pip wheel --no-cache-dir --wheel-dir /wheels \
    -r /requirements/local.txt

# =========================
# Development
# =========================
FROM base AS development

RUN apt-get update && apt-get install -y --no-install-recommends \
    libpq5 \
    postgresql-client \
    netcat-traditional \
    && rm -rf /var/lib/apt/lists/*

COPY --from=builder /wheels /wheels
RUN pip install --no-cache /wheels/* && rm -rf /wheels

COPY . /app
COPY docker/entrypoint.backend.sh /entrypoint.backend.sh
COPY docker/entrypoint.worker.sh /entrypoint.worker.sh
RUN chmod +x /entrypoint.backend.sh /entrypoint.worker.sh

RUN mkdir -p /app/staticfiles /app/mediafiles /app/logs

EXPOSE 8000

ENTRYPOINT ["/entrypoint.backend.sh"]
