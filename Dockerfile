FROM python:3.11-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

RUN apt-get update \
    && apt-get install -y --no-install-recommends build-essential libffi-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements/development.txt /app/requirements/development.txt
RUN python -m pip install --upgrade pip \
    && pip install --no-cache-dir -r /app/requirements/development.txt

COPY . /app
RUN chmod +x /app/entrypoint.sh

EXPOSE 8000 50051

ENTRYPOINT ["/app/entrypoint.sh"]
