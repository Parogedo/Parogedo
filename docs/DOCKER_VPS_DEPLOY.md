# Deploy Parogedo to a VPS with Docker (alongside another site)

This guide deploys **Parogedo** on a VPS that already hosts another website.  
Parogedo runs in Docker on an **internal host port**; the existing host reverse proxy (Nginx or Caddy) routes your Parogedo domain to that port.

## Architecture

```text
Internet
   │
   ▼
Host reverse proxy (Nginx / Caddy)  ← TLS for both domains
   ├── your-other-site.com  → existing app / container
   └── parogedo.com         → 127.0.0.1:8001  → Docker: parogedo-web:8000
                                                      │
                                                      └── Docker network → parogedo-db:5432
```

What runs in Docker for Parogedo:

| Service | Role | Persists across code updates? |
|---------|------|-------------------------------|
| **web** (`parogedo-web`) | Gunicorn + Django + WhiteNoise | No — rebuilt when you deploy code |
| **db** (`parogedo-db`) | PostgreSQL 16 | **Yes** — named volume `parogedo_postgres` |
| Media uploads | Project images, etc. | **Yes** — named volume `parogedo_media` |

**Code vs data:** the app image only holds code and collected static files. Database files and `/media` live in Docker volumes **outside** the image. Updating the site (`git pull` + rebuild `web`) does **not** wipe Postgres or uploads.

Repo files used by this guide:

| File | Purpose |
|------|---------|
| `Dockerfile` | Multi-stage build (Tailwind CSS + Python app) |
| `docker-compose.yml` | `web` + `db` + named volumes for Postgres & media |
| `docker/entrypoint.sh` | wait for DB → migrate → collectstatic → Gunicorn |
| `.dockerignore` | Keep the image small (no `.env`, no media, no local sqlite) |
| `.env` | Secrets and domain settings (not committed) |

---

## 0. Prerequisites on the VPS

- Ubuntu 22.04/24.04 (or similar)
- Docker Engine + Docker Compose plugin
- An existing reverse proxy (Nginx is assumed below)
- A DNS **A record** for Parogedo pointing at the VPS IP  
  Example: `parogedo.com` and `www.parogedo.com`

Install Docker if needed:

```bash
curl -fsSL https://get.docker.com | sh
sudo usermod -aG docker $USER
# log out/in, then:
docker --version
docker compose version
```

---

## 1. Put the project on the VPS

Pick a directory that will **not** collide with your other site, for example:

```bash
sudo mkdir -p /var/www/parogedo
sudo chown $USER:$USER /var/www/parogedo
cd /var/www/parogedo
```

Clone (or upload) the repo:

```bash
git clone <YOUR_REPO_URL> .
# or: scp / rsync your project into /var/www/parogedo
```

You do **not** need a local `data/` folder for media anymore — Docker creates the `parogedo_media` volume automatically.

---

## 2. Create the production `.env`

```bash
cp .env.example .env
nano .env
```

Use values like this (replace domain, secrets, and contact details):

```env
SECRET_KEY=generate-a-long-random-string-here
DEBUG=False
ALLOWED_HOSTS=parogedo.com,www.parogedo.com
CSRF_TRUSTED_ORIGINS=https://parogedo.com,https://www.parogedo.com
BEHIND_PROXY=1
SECURE_SSL_REDIRECT=True
ENABLE_HSTS=False
TIME_ZONE=Africa/Nairobi

# PostgreSQL (required for Docker Compose)
POSTGRES_DB=parogedo
POSTGRES_USER=parogedo
POSTGRES_PASSWORD=generate-a-strong-db-password-here

SITE_NAME=PAROGEDO.
SITE_EMAIL=hello@parogedo.com
SITE_WHATSAPP=2547XXXXXXXX
SITE_PHONE=2547XXXXXXXX
SITE_LOCATION=Nairobi, Kenya
SITE_URL=https://parogedo.com
SITE_INSTAGRAM_URL=https://instagram.com/parogedo
SITE_TIKTOK_URL=https://www.tiktok.com/@parogedo
SITE_LINKEDIN_URL=https://www.linkedin.com/company/parogedo

# First boot only (optional)
DJANGO_SUPERUSER_USERNAME=admin
DJANGO_SUPERUSER_EMAIL=hello@parogedo.com
DJANGO_SUPERUSER_PASSWORD=change-me-now
SEED_ON_START=1
```

Generate secrets:

```bash
python3 -c "import secrets; print(secrets.token_urlsafe(50))"
python3 -c "import secrets; print(secrets.token_urlsafe(24))"
```

Notes:

- `POSTGRES_PASSWORD` is required; Compose will refuse to start without it.
- Compose wires `POSTGRES_HOST=db` for the web container — you do not set the host in `.env` for Docker.
- Local development can leave `POSTGRES_*` unset and keep using SQLite.
- After the first successful boot, set `SEED_ON_START=0` (or remove it).
- Change the superuser password immediately after first login.
- Keep `.env` off git (already gitignored).

---

## 3. Choose a free host port

Your other site already uses some ports. Parogedo defaults to **host `8001` → container `8000`**.

Check what is in use:

```bash
sudo ss -tulpn | grep LISTEN
```

If `8001` is taken, edit `docker-compose.yml`:

```yaml
ports:
  - "8010:8000"   # example alternative
```

Use that same host port in the Nginx config below. Postgres is **not** published on the host — only `web` can reach `db` on the Docker network.

---

## 4. Build and start Parogedo

```bash
cd /var/www/parogedo
docker compose build
docker compose up -d
docker compose logs -f web
```

You should see Postgres become healthy, then migrate / collectstatic, then Gunicorn.

Quick checks:

```bash
# App responding on the host port
curl -I http://127.0.0.1:8001/

# Both containers up
docker compose ps

# Volumes exist (DB + media survive rebuilds)
docker volume ls | grep parogedo
```

Stop following logs with `Ctrl+C`.

---

## 5. Point your existing Nginx at Parogedo (do not break the other site)

Create a **new** site file. Do **not** overwrite the other website’s config.

```bash
sudo nano /etc/nginx/sites-available/parogedo.conf
```

Example (HTTP first; Certbot will add HTTPS):

```nginx
server {
    listen 80;
    listen [::]:80;
    server_name parogedo.com www.parogedo.com;

    client_max_body_size 25M;

    location / {
        proxy_pass http://127.0.0.1:8001;
        proxy_http_version 1.1;

        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_set_header X-Forwarded-Host $host;
        proxy_redirect off;
    }
}
```

Media is served by Django/Gunicorn from the `parogedo_media` volume (path `/data/media` inside the container). You do not need an Nginx `alias` for media unless you later bind-mount media onto the host on purpose.

Enable and reload **without** disabling the other site:

```bash
sudo ln -s /etc/nginx/sites-available/parogedo.conf /etc/nginx/sites-enabled/parogedo.conf
sudo nginx -t
sudo systemctl reload nginx
```

### If you use Caddy instead of Nginx

```caddy
parogedo.com, www.parogedo.com {
    encode gzip
    reverse_proxy 127.0.0.1:8001
}
```

Reload Caddy as you normally do for that server.

---

## 6. HTTPS with Let’s Encrypt

With Nginx + Certbot:

```bash
sudo apt update
sudo apt install -y certbot python3-certbot-nginx
sudo certbot --nginx -d parogedo.com -d www.parogedo.com
```

Confirm auto-renew:

```bash
sudo certbot renew --dry-run
```

After TLS works, keep these in `.env`:

```env
CSRF_TRUSTED_ORIGINS=https://parogedo.com,https://www.parogedo.com
SITE_URL=https://parogedo.com
BEHIND_PROXY=1
SECURE_SSL_REDIRECT=True
```

Recreate **web** so env changes apply (DB volume is untouched):

```bash
docker compose up -d --force-recreate web
```

---

## 7. First admin login + content

1. Open `https://parogedo.com/admin/`
2. Log in with the superuser from `.env`
3. Change the password
4. Confirm projects, journal, FAQs, clients, etc.
5. Set `SEED_ON_START=0` in `.env` and recreate web only:

```bash
docker compose up -d --force-recreate web
```

Optional one-shot seed later:

```bash
docker compose exec web python manage.py seed_site_content
```

---

## 8. Day-2 operations

### Update code without touching DB or media

This is the normal deploy path. Postgres and uploads stay on their volumes.

```bash
cd /var/www/parogedo
git pull
docker compose build web
docker compose up -d web
```

Do **not** run `docker compose down -v` or `docker volume rm` unless you intend to delete data.

### View logs

```bash
docker compose logs -f --tail=200 web
docker compose logs -f --tail=100 db
```

### Django shell / management

```bash
docker compose exec web python manage.py createsuperuser
docker compose exec web python manage.py migrate
```

### Backups (important)

PostgreSQL dump + media volume:

```bash
mkdir -p ~/backups

# Database dump (safe while containers are running)
docker compose exec -T db pg_dump -U "$POSTGRES_USER" "$POSTGRES_DB" \
  > ~/backups/parogedo-db-$(date +%F).sql

# Or without relying on shell env — substitute your values:
# docker compose exec -T db pg_dump -U parogedo parogedo > ~/backups/parogedo-db-$(date +%F).sql

# Media (from the named volume)
docker run --rm -v parogedo_media:/data -v "$HOME/backups:/backup" alpine \
  tar -czf /backup/parogedo-media-$(date +%F).tar.gz -C /data .
```

List volumes:

```bash
docker volume ls | grep parogedo
```

Restore examples (stop web first if restoring DB):

```bash
# Restore DB
docker compose stop web
docker compose exec -T db psql -U parogedo -d parogedo < ~/backups/parogedo-db-YYYY-MM-DD.sql
docker compose start web

# Restore media
docker run --rm -v parogedo_media:/data -v "$HOME/backups:/backup" alpine \
  sh -c "rm -rf /data/* && tar -xzf /backup/parogedo-media-YYYY-MM-DD.tar.gz -C /data"
```

### Stop / start

```bash
docker compose stop
docker compose start
```

---

## 9. Coexisting safely with the other website

Do:

- Use a **separate directory** (`/var/www/parogedo`)
- Use a **separate Docker Compose project** / container names (`parogedo-web`, `parogedo-db`)
- Use a **separate host port** (`8001`, `8010`, …)
- Use a **separate Nginx server block** for the Parogedo domain
- Keep Postgres on the Compose network only (no host `5432` publish unless you need it)
- Keep the other site’s `sites-enabled` file untouched

Do not:

- Bind Parogedo to host ports `80`/`443` (those belong to the host proxy)
- Mount the project directory over `/app` in Compose (that would mix code with runtime)
- Run `docker compose down -v` during routine updates
- Point both domains at the same upstream port by mistake

Quick isolation check:

```bash
docker ps --format 'table {{.Names}}\t{{.Ports}}\t{{.Status}}'
sudo nginx -T | grep -E 'server_name|proxy_pass'
```

---

## 10. Troubleshooting

| Symptom | Likely fix |
|---------|------------|
| `502 Bad Gateway` | Container down, wrong port in Nginx, or app still starting → `docker compose ps` / `logs` |
| Web exits waiting for DB | Check `POSTGRES_PASSWORD` in `.env`; `docker compose logs db` |
| CSS missing | Rebuild image (`npm run build:css` in Docker build) + check `collectstatic` in logs |
| Admin CSRF errors | Set `CSRF_TRUSTED_ORIGINS=https://your-domain` and `BEHIND_PROXY=1` |
| DisallowedHost | Add the domain to `ALLOWED_HOSTS` |
| Uploads disappear after recreate | Confirm volume `parogedo_media` still exists; never use `down -v` for updates |
| DB empty after “update” | You likely removed `parogedo_postgres`; restore from `pg_dump` backup |
| Port already allocated | Change `"8001:8000"` in `docker-compose.yml` and update Nginx |

Useful commands:

```bash
docker compose logs --tail=100 web db
curl -I http://127.0.0.1:8001/admin/
docker volume inspect parogedo_postgres parogedo_media
sudo nginx -t
```

---

## 11. Optional hardening

- Set `ENABLE_HSTS=True` only after HTTPS is confirmed stable
- Restrict `/admin/` by IP in Nginx if you want extra lock-down
- Copy Postgres dumps and media tarballs off-box (S3, another server, or encrypted sync)
- Rotate `POSTGRES_PASSWORD` / `SECRET_KEY` periodically; keep backups before rotating DB credentials

---

## Checklist

- [ ] DNS A records for Parogedo domain(s)
- [ ] Project at `/var/www/parogedo` (or similar)
- [ ] Production `.env` with strong `SECRET_KEY` and `POSTGRES_PASSWORD`
- [ ] Free host port chosen and set in Compose + Nginx
- [ ] `docker compose up -d` shows **web** and **db** healthy
- [ ] Volumes `parogedo_postgres` and `parogedo_media` exist
- [ ] Nginx site for Parogedo only (other site unchanged)
- [ ] Certbot TLS installed
- [ ] Admin login works; seed disabled after first boot
- [ ] Backup plan for Postgres dumps + media volume
- [ ] Deploy habit: `build web` + `up -d web` only (no `-v`)

Once those are done, Parogedo should be live at your domain without disturbing the other site, and code updates will not wipe the database or uploaded files.
