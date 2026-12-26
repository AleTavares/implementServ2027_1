# ---------- estágio 1: build (instala dependências em um venv)
FROM python:3.12-slim AS build
WORKDIR /app
RUN python -m venv /venv
COPY requirements.txt .
RUN /venv/bin/pip install --no-cache-dir -r requirements.txt

# ---------- estágio 2: runtime (imagem final enxuta, sem ferramentas de build)
FROM python:3.12-slim
ENV PATH="/venv/bin:$PATH" PYTHONUNBUFFERED=1
WORKDIR /app
COPY --from=build /venv /venv
COPY app.py .
RUN useradd --create-home --uid 10001 colheita && chown -R colheita /app
USER colheita
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=3s CMD python -c "import urllib.request;urllib.request.urlopen('http://localhost:8000/health')"
CMD ["gunicorn", "app:application", "--bind", "0.0.0.0:8000", "--workers", "2", "--access-logfile", "-"]
