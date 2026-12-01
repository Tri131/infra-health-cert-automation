# Infrastructure Health & TLS Certificate Lifecycle Monitor

Lightweight, containerized Python utility designed to proactively monitor SSL/TLS certificate expiration across critical endpoints and prevent production outages.

### Key Features
- Automated SSL handshake inspection and expiry countdown alerts
- JSON-structured logging ready for Prometheus/Grafana or CloudWatch ingestion
- Hardened non-root Docker container (`python:3.11-slim`)
