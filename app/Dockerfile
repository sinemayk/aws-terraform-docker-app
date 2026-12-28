# ---- Stage 1: build dependencies ----
FROM python:3.12-slim AS builder

WORKDIR /build

COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt
# --prefix=/install: paketleri ayrı bir klasöre kurar, böylece tek COPY ile taşıyabiliriz.

# ---- Stage 2: final runtime image ----
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY --from=builder /install /usr/local
COPY . .

RUN useradd --create-home appuser
USER appuser

EXPOSE 5000

HEALTHCHECK --interval=30s --timeout=3s --start-period=10s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/health', timeout=2)"

# Docker'ın konteynerin sağlıklı olup olmadığını düzenli sorgulamasını sağlar. 
# slim imajda curl yok, bu yüzden Python'un kendi kütüphanesini kullanıyoruz. 
# Cevap gelmezse veya hata dönerse konteyner unhealthy işaretlenir.
# docker ps'te "(healthy)" yazısını göreceksin. 
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]