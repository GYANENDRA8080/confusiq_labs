# ConfusIQ Labs — Django Base Project

**From Confusion to Clarity.**

Yeh aapke YouTube channel **ConfusIQ Labs** ke liye ek clean, modular Django
project **base setup** hai. Isme abhi sirf structure aur do demo apps
(`core`, `api`) hain — asli features (public health data analysis, learning
content, funding agency data, Excel/lat-lon import + map, AI chatbot) aap
aage khud, ek-ek karke, isi structure ke upar add karenge.

---

## 🧱 Kya-kya already set hai

- Django 5 project, **settings split** in `base.py` / `dev.py` / `prod.py`
- **Django REST Framework** — function-based (`@api_view`) aur class-based
  (`ModelViewSet`) dono style ka example
- **htmx** — bina JS likhe partial-page updates (`core/htmx/clock/` demo)
- **Django Admin** — brand-customized, do demo models register hain
  (`Announcement`, `RoadmapModule`)
- **Project URLs vs App URLs alag** — `config/urls.py` sirf include karta
  hai, har app apna `urls.py` khud maintain karta hai
- Themed homepage/templates (aapke logo ke colors — navy + cyan)
- `requirements.txt`, `.env.example`, `.gitignore` — production-ready base

---

## 🚀 Setup (pehli baar)

```bash
# 1) Project folder me jao
cd confusiq_labs

# 2) Virtual environment banao aur activate karo
python -m venv venv
source venv/bin/activate            # Windows: venv\Scripts\activate

# 3) Dependencies install karo
pip install -r requirements.txt

# 4) .env file banao
cp .env.example .env
# .env kholke SECRET_KEY change kar dena (kuch bhi random string)

# 5) Database migrate karo (SQLite apne aap ban jayegi)
python manage.py migrate

# 6) Admin ke liye superuser banao
python manage.py createsuperuser

# 7) Server chalao
python manage.py runserver
```

Ab kholo:
- Homepage → http://127.0.0.1:8000/
- Dashboard → http://127.0.0.1:8000/dashboard/
- Admin → http://127.0.0.1:8000/admin/
- API root (browsable) → http://127.0.0.1:8000/api/
- Health check API → http://127.0.0.1:8000/api/health/

Homepage par roadmap cards khaali dikhengi jab tak aap Admin panel me jaake
**Core → Roadmap modules** me kuch entries add na karo (e.g. "Public Health
Data Analysis", "Learning Content", "Funding Agency Tracker", "AI Chatbot").

---

## 📁 Project Structure

```
confusiq_labs/
├── manage.py
├── requirements.txt
├── .env.example
├── config/                 <-- project-level setup (isse chhedne ki zaroorat kam padegi)
│   ├── settings/
│   │   ├── base.py         <-- shared settings
│   │   ├── dev.py          <-- local dev (default)
│   │   └── prod.py         <-- production
│   ├── urls.py             <-- SIRF includes, koi actual route yaha nahi
│   ├── wsgi.py
│   └── asgi.py
├── apps/                   <-- yaha aap saare feature apps banaoge
│   ├── core/                <-- homepage, dashboard, shared models
│   │   ├── models.py         (Announcement, RoadmapModule — demo/reference)
│   │   ├── views.py           (function-based views)
│   │   ├── urls.py            (app_name = "core")
│   │   └── admin.py
│   └── api/                 <-- SAARE REST endpoints yaha se expose hote hain
│       ├── serializers.py
│       ├── views.py           (function + class based demo)
│       └── urls.py            (app_name = "api")
├── templates/
│   ├── base.html            <-- master layout (navbar/footer/htmx/fonts yaha)
│   ├── partials/             <-- navbar.html, footer.html
│   ├── core/                 <-- home.html, dashboard.html, htmx fragments
│   └── admin/base_site.html  <-- admin panel branding override
├── static/
│   ├── css/style.css        <-- poora brand theme yahi ek file me
│   ├── js/main.js
│   └── img/logo.png          <-- aapka channel logo
└── media/                   <-- future uploads (Excel files, reports, etc.)
```

---

## ➕ Naya app/feature add karne ka tarika

Jab bhi koi naya module banana ho (health data analysis, learning content,
funding agency, chatbot, waghera), yeh 4 steps follow karna:

```bash
# 1) App banao 'apps/' folder ke andar
python manage.py startapp health_data apps/health_data
```

```python
# 2) apps/health_data/apps.py me 'name' fix karo
class HealthDataConfig(AppConfig):
    name = "apps.health_data"
```

```python
# 3) config/settings/base.py -> LOCAL_APPS list me add karo
LOCAL_APPS = [
    "apps.core",
    "apps.api",
    "apps.health_data",   # <-- yeh line add
]
```

```python
# 4) config/urls.py me include karo ("FUTURE APPS" section already comment
#    me tayaar hai, bas uncomment karo)
path("health-data/", include("apps.health_data.urls")),
```

Isi pattern se `learning`, `funding`, `chatbot` bhi add hote jayenge —
**project setup ka URL (`config/urls.py`) aur naye feature ka URL
(`apps/<app>/urls.py`) hamesha alag rehte hain**, isliye kabhi conflict
nahi hoga aur ek app hataana ho to bas 2-3 lines comment karni hongi.

### REST API add karna
Naye app ka data bhi bahar expose karna ho to usi pattern me
`apps/api/serializers.py` aur `apps/api/views.py` me entry add karo, ya
bade app ke liye uske apne andar `serializers.py`/`views.py` bana ke
`apps/api/urls.py` me router register kar do.

---

## 🗺️ Aapka roadmap (future modules — reference ke liye)

| Module | Kya hoga | Suggested packages (abhi requirements.txt me comment hain) |
|---|---|---|
| Public Health Data Analysis | Excel/CSV upload, cleaning, charts | `pandas`, `openpyxl` |
| Lat/Long → Map + Distance | Excel me lat/long import karke boundary/distance dikhana | `geopy` (distance), `django-leaflet` ya `folium` (map) |
| Learning Content | Courses/articles/videos ka CMS | Django Admin + `core` jaisa pattern |
| Funding Agency Data | Grants/funders ka database + search | REST API + Admin |
| AI Chatbot | Website par chatbot widget | `openai`/`anthropic` client + ek naya `apps/chatbot` |

Jab in me se koi module banana shuru karo, upar wala "Naya app add karne ka
tarika" follow karna — base structure isi ke liye design kiya gaya hai.

---

## 🧪 Useful commands

```bash
python manage.py runserver          # dev server
python manage.py makemigrations     # naye/changed models ke baad
python manage.py migrate            # database me apply karna
python manage.py createsuperuser    # admin login banane ke liye
python manage.py collectstatic      # production deploy se pehle
python manage.py test               # tests chalane ke liye
```

## 🌐 Production me deploy karte waqt

```bash
export DJANGO_SETTINGS_MODULE=config.settings.prod
```
`.env` me `DEBUG=False`, `ALLOWED_HOSTS`, `DATABASE_URL` set karna na
bhoolna. Static files ke liye `whitenoise` already configured hai.

---

Made for **ConfusIQ Labs** 🎥 — happy building!
