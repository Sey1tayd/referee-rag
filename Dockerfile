FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    HF_HOME=/app/.hf

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends curl \
    && rm -rf /var/lib/apt/lists/*

# CPU-only torch: the default PyPI wheel drags in ~2.5GB of CUDA libraries that
# are useless on Railway (no GPU) and blow past the image size limit.
COPY requirements.txt .
RUN pip install torch --index-url https://download.pytorch.org/whl/cpu \
    && pip install -r requirements.txt

COPY . .

# Bake the embedding model into the image so the first request isn't a 1GB
# download, and so a cold restart doesn't stall.
RUN python -c "from sentence_transformers import SentenceTransformer as M; \
    import os; M(os.environ.get('EMBED_MODEL','intfloat/multilingual-e5-base'))"

# DJANGO_DEBUG must match the runtime value here -- settings.py picks the
# staticfiles storage backend (plain vs. manifest/hashed) based on DEBUG, and
# a mismatch between build-time and run-time leaves the manifest missing
# entries WhiteNoise then 500s on at request time.
RUN DJANGO_SECRET_KEY=build DJANGO_DEBUG=0 python manage.py collectstatic --noinput

CMD python manage.py migrate --noinput && \
    gunicorn dys.wsgi:application --bind 0.0.0.0:${PORT:-8000} --workers 2 --threads 4 --timeout 300
