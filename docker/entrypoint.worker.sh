#!/bin/bash
set -e

echo "Waiting for PostgreSQL..."
while ! nc -z db 5432; do sleep 0.2; done

echo "Waiting for Redis..."
while ! nc -z redis 6379; do sleep 0.2; done

exec "$@"
