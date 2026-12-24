FROM python:3.11-slim AS base

WORKDIR /usr/local/app

RUN apt-get update && \
    apt-get install -y --no-install-recommends curl && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

FROM base AS dev

RUN pip install watchdog

CMD ["python", "app.py"]

FROM base AS final

COPY app.py .
COPY templates/ ./templates/
COPY static/ ./static/

EXPOSE 80

CMD ["gunicorn", "app:app", "-b", "0.0.0.0:80", "--workers", "2"]
