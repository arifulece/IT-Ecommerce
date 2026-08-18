# TechBazaar BD — IT Equipment E-Commerce Platform

A production-ready, Dockerized Django 5 e-commerce platform for a Bangladeshi IT equipment
business: new & used devices, trade-ins ("Sell Your Device"), and IT servicing bookings.

## Stack

| Layer      | Technology                                  |
|------------|----------------------------------------------|
| Backend    | Django 5 + Django REST Framework              |
| Frontend   | Django templates + Tailwind CSS (CDN)         |
| Database   | PostgreSQL 16                                 |
| Cache/Sessions | Redis 7                                   |
| App server | Gunicorn                                      |
| Reverse proxy | Nginx                                     |
| Container  | Docker + Docker Compose                       |

## Project layout

```
ecommerce/
├── docker-compose.yml
├── .env.example
├── nginx/
│   └── nginx.conf
└── backend/
    ├── Dockerfile
    ├── requirements.txt
    ├── manage.py
    ├── config/            # settings, urls, wsgi/asgi
    ├── apps/
    │   ├── core/          # home, offers, contact
    │   ├── accounts/      # register/login/profile/orders/wishlist
    │   ├── catalog/       # categories, brands, products, DRF API, seed_data command
    │   ├── orders/        # session cart, checkout, orders, wishlist
    │   ├── sell/          # "Sell Your Device" buyback requests
    │   └── services/      # bookable IT services
    └── templates/
```

## Category tree (seeded automatically)

```
Laptop            -> New Laptop, Used Laptop
Desktop           -> New Desktop, Used Desktop
Printer & Scanner -> Printer, Scanner, MFP
CCTV & Camera     -> CCTV Camera, IP Camera, DVR, NVR
Components        -> RAM, SSD, HDD, Processor, Motherboard, Power Supply
UPS & Power       -> UPS, Used UPS, UPS Battery, Adapter
Networking        -> Router, Switch, LAN Cable, Connector, Patch Cord
Accessories       -> Keyboard, Mouse, Monitor, Webcam, Cables
```

## Services (seeded automatically)

IT Service · Desktop Repair & Servicing · Laptop Repair & Servicing ·
Printer Repair & Servicing · CCTV Installation · CCTV Repair & Maintenance ·
Networking Installation · Windows/Linux Installation · Data Backup & Recovery ·
SSD/RAM Upgrade · Computer Cleaning & Maintenance · On-site IT Support

## Quick start (Docker)

```bash
cd ecommerce
cp .env.example .env
# edit .env: set a real DJANGO_SECRET_KEY, DB creds, and superuser password

docker compose up -d --build
```

On first boot, the `backend` container automatically:
1. Runs migrations
2. Collects static files
3. Runs `seed_data` — creates the category tree, 24 brands, 12 services, and a Django superuser
4. Starts Gunicorn behind Nginx

The site is served at **http://localhost:8080**
Django admin: **http://localhost:8080/admin/** (login with `DJANGO_SUPERUSER_USERNAME` / `DJANGO_SUPERUSER_PASSWORD` from `.env`)

## Useful Docker commands

```bash
# Tail logs
docker compose logs -f backend

# Run a management command
docker compose exec backend python manage.py createsuperuser
docker compose exec backend python manage.py shell

# Rebuild after code changes
docker compose up -d --build backend

# Full teardown (including volumes / DB data)
docker compose down -v
```

## Environment variables (`.env`)

| Variable | Purpose |
|---|---|
| `DJANGO_SECRET_KEY` | Django secret key — set a long random value in production |
| `DJANGO_DEBUG` | `True`/`False` — set `False` in production |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated list of allowed hostnames/IPs |
| `POSTGRES_DB/USER/PASSWORD` | PostgreSQL credentials |
| `DATABASE_URL` | Full DB connection string used by Django |
| `REDIS_URL` | Redis connection string (cache + sessions) |
| `SITE_NAME`, `CURRENCY` | Storefront branding |
| `DJANGO_SUPERUSER_*` | Auto-created admin account on first boot |

## Adding products

Everything is manageable from the Django admin (`/admin/`):
- **Catalog → Products**: add name, category, brand, condition (new/used grade),
  price, compare-at price (for showing a discount), specs (JSON key/value), and images.
- **Catalog → Categories** / **Brands**: extend the tree or brand list any time.
- **Services → Service items**: adjust starting prices or add new bookable services.
- **Sell → Sell requests**: review incoming device buyback submissions, set an
  offered price, and update status (New → Reviewing → Offer Sent → Accepted → Completed).
- **Services → Service bookings**: manage technician bookings and quoted prices.
- **Orders → Orders**: track and update order status (Pending → Confirmed → Shipped → Delivered).

## Payments

Checkout currently models **bKash, Nagad, and Cash on Delivery** as payment method
choices on the `Order` model. This records the customer's chosen method; it does not
yet call the bKash/Nagad payment gateway APIs. To go live with real bKash/Nagad
checkout, integrate their Checkout/Merchant API in `apps/orders/views.checkout()`
before creating the `Order`, and store the gateway transaction ID on the order.

## Production hardening checklist

- [ ] Set `DJANGO_DEBUG=False` and a strong `DJANGO_SECRET_KEY`
- [ ] Set `DJANGO_ALLOWED_HOSTS` to your real domain
- [ ] Put Nginx behind HTTPS (Let's Encrypt / Certbot, or a reverse proxy like Traefik)
- [ ] Change the default superuser password immediately after first login
- [ ] Point `POSTGRES_*` credentials at strong, non-default values
- [ ] Set up regular `pg_dump` backups of the `postgres_data` volume
- [ ] Configure real bKash/Nagad merchant API credentials
- [ ] Add a CDN or object storage (e.g. S3/MinIO) for `MEDIA_ROOT` if traffic grows
