# Deploy qo'llanma — research.urdu.uz

## Arxitektura

```
Foydalanuvchi → NPM (80/443, SSL) → nginx container (8070) → gunicorn (8000) → Django
```

- **NPM** — domen va SSL boshqaruvi
- **nginx** — static/media fayllar berish
- **gunicorn** — Django WSGI server
- **SQLite** — ma'lumotlar bazasi (volume da saqlanadi)

---

## 1. Serverga tayyorgarlik

```bash
# Docker va Docker Compose o'rnatilgan bo'lishi kerak
docker --version
docker compose version
```

## 2. Loyihani serverga ko'chirish

```bash
cd /opt
git clone <repo-url> research-urdu-uz
cd research-urdu-uz
```

## 3. .env faylni sozlash

```bash
nano .env
```

```env
SECRET_KEY=<o'zingizning_maxfiy_kalitingiz>
DEBUG=False
ALLOWED_HOSTS=research.urdu.uz,www.research.urdu.uz
CSRF_TRUSTED_ORIGINS=https://research.urdu.uz,https://www.research.urdu.uz
```

> SECRET_KEY generatsiya qilish: `python3 -c "import secrets; print(secrets.token_urlsafe(50))"`

## 4. Ishga tushirish

```bash
docker compose up -d --build
```

## 5. Admin user yaratish (faqat birinchi marta)

```bash
docker compose exec web python manage.py createsuperuser
```

## 6. NPM (Nginx Proxy Manager) sozlash

| Maydon | Qiymat |
|--------|--------|
| Domain | `research.urdu.uz` |
| Scheme | `http` |
| Forward Hostname / IP | server IP yoki `127.0.0.1` |
| Forward Port | `8070` |
| Block Common Exploits | yoqing |
| SSL | Let's Encrypt, Force SSL |

---

## Foydali buyruqlar

```bash
# Holatni ko'rish
docker compose ps

# Loglarni ko'rish
docker compose logs -f web
docker compose logs -f nginx

# O'zgarishlardan keyin qayta build
docker compose up -d --build

# Django shell
docker compose exec web python manage.py shell

# Yangi migratsiya (model o'zgarsa)
docker compose exec web python manage.py makemigrations
docker compose exec web python manage.py migrate

# Tarjimalarni yangilash
docker compose exec web python manage.py makemessages -l ru -l en
docker compose exec web python manage.py compilemessages

# To'liq to'xtatish
docker compose down

# SQLite backup
docker compose exec web cp /app/data/db.sqlite3 /app/data/backup_$(date +%Y%m%d).sqlite3
```

## SQLite backup (serverda cron bilan)

```bash
crontab -e
```

```cron
0 3 * * * docker compose -f /opt/research-urdu-uz/docker-compose.yml exec -T web cp /app/data/db.sqlite3 /app/data/backup_$(date +\%Y\%m\%d).sqlite3
```

---

## Muammolarni hal qilish

| Muammo | Yechim |
|--------|--------|
| 502 Bad Gateway | `docker compose logs web` — gunicorn ishlaganini tekshiring |
| Static fayllar yuklanmaydi | `docker compose exec web python manage.py collectstatic --noinput` |
| CSRF xatolik | `.env` da `CSRF_TRUSTED_ORIGINS` to'g'ri yozilganini tekshiring |
| Permission denied (media) | `docker compose exec web chmod -R 755 /app/media` |
| DB yo'qoldi | `docker volume ls` — `sqlite_data` volume borligini tekshiring |
