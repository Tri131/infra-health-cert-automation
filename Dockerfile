FROM python:3.11-slim

WORKDIR /app

COPY ssl_health_monitor.py .

RUN useradd -m appuser && chown -R appuser:appuser /app
USER appuser

CMD ["python", "ssl_health_monitor.py"]
