import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def env(key, default=None):
    return os.environ.get(key, default)


def env_bool(key, default=False):
    return str(env(key, default)).lower() in ("1", "true", "yes", "on")


def env_int(key, default):
    try:
        return int(env(key, default))
    except (TypeError, ValueError):
        return default


SECRET_KEY = env("DJANGO_SECRET_KEY", "dev-insecure-change-me")
DEBUG = env_bool("DJANGO_DEBUG", True)
ALLOWED_HOSTS = [h.strip() for h in env("DJANGO_ALLOWED_HOSTS", "127.0.0.1,localhost").split(",") if h.strip()]

# Railway sets RAILWAY_PUBLIC_DOMAIN; trust it automatically.
_railway_domain = env("RAILWAY_PUBLIC_DOMAIN")
if _railway_domain:
    ALLOWED_HOSTS.append(_railway_domain)
    CSRF_TRUSTED_ORIGINS = [f"https://{_railway_domain}"]

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "rag",
    "web",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    # In DEBUG the staticfiles app serves assets and WhiteNoise only warns
    # about the missing (not-yet-collected) STATIC_ROOT.
    *([] if DEBUG else ["whitenoise.middleware.WhiteNoiseMiddleware"]),
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "dys.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "dys.wsgi.application"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}
_db_url = env("DATABASE_URL")
if _db_url:
    import dj_database_url

    DATABASES["default"] = dj_database_url.parse(_db_url, conn_max_age=600)

AUTH_PASSWORD_VALIDATORS = []

LANGUAGE_CODE = "tr"
TIME_ZONE = "Europe/Istanbul"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {
        # Manifest storage 500s on any file that has not been collectstatic'd,
        # so keep it for production only.
        "BACKEND": (
            "django.contrib.staticfiles.storage.StaticFilesStorage"
            if DEBUG
            else "whitenoise.storage.CompressedManifestStaticFilesStorage"
        )
    },
}

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# ---------------------------------------------------------------- app config
DATA_DIR = BASE_DIR / "data"

ES = {
    "url": env("ES_URL", "http://127.0.0.1:9200"),
    "index": env("ES_INDEX", "dys_rules"),
    "username": env("ES_USERNAME"),
    "password": env("ES_PASSWORD"),
}

EMBED = {
    "model": env("EMBED_MODEL", "intfloat/multilingual-e5-base"),
    "dims": env_int("EMBED_DIMS", 768),
}

LLM = {
    "backend": env("LLM_BACKEND", "auto"),
    "ollama_host": env("OLLAMA_HOST", "http://127.0.0.1:11434"),
    "ollama_model": env("OLLAMA_MODEL", "qwen2.5:7b-instruct"),
    "base_url": env("LLM_BASE_URL"),
    "api_key": env("LLM_API_KEY"),
    "model": env("LLM_MODEL"),
    "planner_model": env("PLANNER_MODEL"),
    # Optional: for reasoning-capable OpenAI-compatible models (e.g. Groq's
    # gpt-oss family) whose hidden "reasoning" tokens otherwise eat the whole
    # completion budget before any JSON content is written. Unset by default
    # so it's a no-op against backends that don't support the field.
    "reasoning_effort": env("LLM_REASONING_EFFORT"),
}

RETRIEVAL = {
    "top_k": env_int("RETRIEVAL_TOP_K", 8),
    "bm25_candidates": env_int("BM25_CANDIDATES", 50),
    "knn_candidates": env_int("KNN_CANDIDATES", 50),
}

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"console": {"class": "logging.StreamHandler"}},
    "root": {"handlers": ["console"], "level": "INFO"},
    "loggers": {
        # A down search cluster logs a full traceback per retry; we handle the
        # failure ourselves and surface it in the UI.
        "opensearch": {"level": "ERROR"},
        "urllib3": {"level": "WARNING"},
    },
}
