#!/bin/sh
set -eu

mkdir -p /data/media /app/staticfiles

# Wait for Postgres when POSTGRES_HOST is set (Docker Compose).
if [ "${POSTGRES_HOST:-}" != "" ]; then
  echo "Waiting for PostgreSQL at ${POSTGRES_HOST}:${POSTGRES_PORT:-5432}..."
  python <<'PY'
import os, socket, time

host = os.environ.get("POSTGRES_HOST", "db")
port = int(os.environ.get("POSTGRES_PORT", "5432"))
deadline = time.time() + 60
while time.time() < deadline:
    try:
        with socket.create_connection((host, port), timeout=2):
            print("PostgreSQL is reachable")
            break
    except OSError:
        time.sleep(1)
else:
    raise SystemExit(f"Timed out waiting for PostgreSQL at {host}:{port}")
PY
fi

python manage.py migrate --noinput
python manage.py collectstatic --noinput

# Optional first boot: create a superuser when env vars are present.
if [ "${DJANGO_SUPERUSER_USERNAME:-}" != "" ] \
  && [ "${DJANGO_SUPERUSER_PASSWORD:-}" != "" ]; then
  python manage.py shell <<'PY'
import os
from django.contrib.auth import get_user_model

User = get_user_model()
username = os.environ["DJANGO_SUPERUSER_USERNAME"]
email = os.environ.get("DJANGO_SUPERUSER_EMAIL", "")
password = os.environ["DJANGO_SUPERUSER_PASSWORD"]
if not User.objects.filter(username=username).exists():
    User.objects.create_superuser(username=username, email=email, password=password)
    print(f"Created superuser {username}")
else:
    print(f"Superuser {username} already exists")
PY
fi

# Optional: seed FAQs only (set SEED_ON_START=1). Never seeds projects/journal/partners.
if [ "${SEED_ON_START:-0}" = "1" ]; then
  python manage.py seed_site_content
fi

exec "$@"
