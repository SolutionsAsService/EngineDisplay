"""Settings for EngineDisplay: a small Django project that renders three FreeCAD engine models.

`python manage.py runserver` for development; `python manage.py freeze` writes the static site to site/.
"""
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DEBUG = os.environ.get("DJANGO_DEBUG", "1") == "1"
SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "dev-only-not-a-secret")
ALLOWED_HOSTS = ["*"] if DEBUG else ["enginedisplay.shadw.app", "localhost", "testserver"]
SITE_ORIGIN = "https://enginedisplay.shadw.app"

INSTALLED_APPS = ["django.contrib.staticfiles", "engines"]
MIDDLEWARE = ["django.middleware.security.SecurityMiddleware", "django.middleware.common.CommonMiddleware"]
ROOT_URLCONF = "config.urls"
TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates",
    "APP_DIRS": True,
    "OPTIONS": {"context_processors": ["django.template.context_processors.request", "engines.context.site"]},
}]
WSGI_APPLICATION = "config.wsgi.application"
DATABASES = {}  # no database: the site is rendered from models/engines.json
USE_TZ = True
STATIC_URL = "/assets/"
STATIC_ROOT = BASE_DIR / "site" / "assets"
MODELS_DIR = BASE_DIR / "models"
FREEZE_DIR = BASE_DIR / "site"
DEFAULT_AUTO_FIELD = "django.db.models.AutoField"
