#!/bin/sh
set -e

echo "Starting DemoMS..."

# Apply migrations or other pre-run hooks here if needed

exec uvicorn runserver:application \
  --host 0.0.0.0 \
  --port 8000 \
  --workers ${WORKERS:-2}
