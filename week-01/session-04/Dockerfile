FROM python:3.12-slim
RUN pip install --no-cache-dir fastapi==0.115.12 uvicorn==0.34.2
RUN mkdir -p /data && chown 65534:65534 /data
ENV APP_DB=/data/app.db PYTHONDONTWRITEBYTECODE=1
USER 65534:65534
WORKDIR /workspace
