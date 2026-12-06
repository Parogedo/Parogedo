# Deploy Parogedo on the ExtraPaints VPS

Parogedo shares the Contabo VPS with **ExtraPaints**. ExtraPaints Docker nginx owns public ports **80/443** and reverse-proxies Parogedo. **Do not bind Parogedo to 80/443.**

## Live server facts

| Item | Value |
|------|--------|
| IP | `157.173.105.115` |
| SSH | `ssh root@157.173.105.115` |
| Parogedo code | `/home/james/parogedo` |
| ExtraPaints (edge proxy) | `/home/james/extrapaints` |
| GitHub | https://github.com/Parogedo/Parogedo |
| Domains | `parogedo.co.ke`, `www.parogedo.co.ke` |
| App host port | `127.0.0.1:8001` → container `8000` |
| Containers | `parogedo-web`, `parogedo-db` |
| Volumes | `parogedo_postgres`, `parogedo_media` |
| Nginx vhost | `/home/james/extrapaints/nginx/parogedo.conf` → `http://172.17.0.1:8001` |
| TLS certs | `/etc/letsencrypt/live/parogedo.co.ke/` |

**Never run** `docker compose down -v` (destroys DB + media).

## Architecture

```text
Internet
  → extrapaints_nginx (:80/:443)
       ├── extrapaints.co.ke → extrapaints_web
       └── parogedo.co.ke / www → 172.17.0.1:8001 → parogedo-web:8000 → parogedo-db
```

| Service | Role | Survives code updates? |
|---------|------|------------------------|
| `parogedo-web` | Gunicorn + Django + WhiteNoise | No — rebuild on deploy |
| `parogedo-db` | PostgreSQL 16 | **Yes** — volume `parogedo_postgres` |
| Media | Admin uploads | **Yes** — volume `parogedo_media` |

Partners on the homepage strip use **uploaded logos only** (no static `logo_path`). Seed creates **FAQs only** — not projects, journal, or partners.

---

## Production `.env` (Parogedo)

```env
DEBUG=False
ALLOWED_HOSTS=parogedo.co.ke,www.parogedo.co.ke,127.0.0.1,localhost
CSRF_TRUSTED_ORIGINS=https://parogedo.co.ke,https://www.parogedo.co.ke
BEHIND_PROXY=1
SECURE_SSL_REDIRECT=True
SITE_URL=https://parogedo.co.ke

POSTGRES_DB=parogedo
POSTGRES_USER=parogedo
POSTGRES_PASSWORD=<strong-password>

# Optional first boot only — FAQs. Then set to 0:
# SEED_ON_START=1
SEED_ON_START=0
```

---

## Safe code update (keeps DB + media)

```bash
cd /home/james/parogedo
git pull
docker compose build web
docker compose up -d web
docker compose ps
curl -I -H "Host: parogedo.co.ke" http://127.0.0.1:8001/
```

If `.env` changed:

```bash
cd /home/james/parogedo
docker compose up -d --force-recreate web
```

### Clear demo projects / journal / partners (once)

After an accidental full seed on the server, remove demo CMS rows (**FAQs are kept**):

```bash
cd /home/james/parogedo
# Preview:
docker compose exec web python manage.py clear_demo_content
# Delete:
docker compose exec web python manage.py clear_demo_content --yes
```

Then add real partners in admin with **uploaded logos**, and real projects/journal as needed.

Optional FAQ-only reseed:

```bash
docker compose exec web python manage.py seed_site_content
```

---

## App health check

```bash
cd /home/james/parogedo
docker compose ps
curl -I -H "Host: parogedo.co.ke" http://127.0.0.1:8001/
```

Expect `200` or `301` to `https://parogedo.co.ke/`.  
Bare `curl` without `Host` may return `400 DisallowedHost` — that can be normal.

```bash
docker volume ls | grep parogedo
ss -tulpn | grep -E ':8001|:80|:443'
docker compose logs --tail=80 web
```

---

## ExtraPaints nginx / TLS (critical)

ExtraPaints nginx loads **every** file in `/home/james/extrapaints/nginx/`.  
If `parogedo.conf` points at SSL files that do not exist, nginx crash-loops and **both** sites go down.  
Only enable HTTPS `parogedo.conf` **after** the cert exists.

### SSL setup order

1. Confirm DNS A `@` → `157.173.105.115`, `www` CNAME → `parogedo.co.ke`
2. Confirm app on 8001 with Host header
3. `apt update && apt install -y certbot` if needed
4. Stop ExtraPaints nginx:
   ```bash
   cd /home/james/extrapaints
   docker compose -p extrapaints stop nginx
   ```
5. Issue cert:
   ```bash
   certbot certonly --standalone -d parogedo.co.ke -d www.parogedo.co.ke
   ```
6. Confirm: `ls /etc/letsencrypt/live/parogedo.co.ke/`
7. Enable `/home/james/extrapaints/nginx/parogedo.conf` only after cert exists
8. Start nginx:
   ```bash
   docker compose -f docker-compose.yml -f docker-compose.production.yml -p extrapaints up -d nginx
   ```
9. Verify both:
   ```bash
   curl -I https://parogedo.co.ke/
   curl -I https://www.extrapaints.co.ke/
   ```

### Emergency fix (nginx crash-loop)

```bash
mv /home/james/extrapaints/nginx/parogedo.conf /home/james/parogedo.conf.bak
cd /home/james/extrapaints
docker compose -f docker-compose.yml -f docker-compose.production.yml -p extrapaints up -d nginx
```

### Reload proxy after Parogedo nginx edits

Only after cert exists:

```bash
cd /home/james/extrapaints
# edit nginx/parogedo.conf if needed
docker compose -f docker-compose.yml -f docker-compose.production.yml -p extrapaints up -d nginx
curl -I https://parogedo.co.ke/
curl -I https://www.extrapaints.co.ke/
```

Multi-site source of truth: ExtraPaints repo `docs/MULTI-SITE-VPS.md`.

---

## DNS

- cPanel zone / Cloudoon nameservers: `ns1.cloudoon.com`, `ns2.cloudoon.net`, `ns3.cloudoon.org`
- A `@` → `157.173.105.115`
- `www` CNAME → `parogedo.co.ke`
- Do not change ExtraPaints DNS when working on Parogedo

---

## Do not

- `docker compose down -v` or `docker volume rm …` for routine updates
- Bind Parogedo to host 80/443
- Overwrite ExtraPaints `default.conf`
- Add HTTPS `parogedo.conf` before the cert exists
- Seed projects / journal / partners on production (FAQs only)

---

## Agent workflow

1. Change code in the Parogedo repo → commit → push to GitHub  
2. On VPS: `cd /home/james/parogedo && git pull && docker compose build web && docker compose up -d web`  
3. Verify with Host-header curl and the live domain  
4. Touch ExtraPaints only if Parogedo nginx/proxy config must change  

---

## Checklist

- [ ] DNS points at `157.173.105.115`
- [ ] `.env` has strong `SECRET_KEY` + `POSTGRES_PASSWORD`
- [ ] `parogedo-web` + `parogedo-db` healthy; volumes present
- [ ] Host port `8001` only (not 80/443)
- [ ] Cert exists before HTTPS `parogedo.conf`
- [ ] ExtraPaints nginx healthy for **both** domains
- [ ] `SEED_ON_START=0`; demo CMS cleared if needed
- [ ] Partners added via admin with **uploaded** logos
