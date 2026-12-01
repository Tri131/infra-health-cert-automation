import ssl
import socket
import datetime
import urllib.request
import json
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

ENDPOINTS = [
    {"host": "google.com", "port": 443},
    {"host": "github.com", "port": 443}
]

WARNING_DAYS = 30

def check_ssl_expiry(hostname: str, port: int = 443) -> dict:
    context = ssl.create_default_context()
    try:
        with socket.create_connection((hostname, port), timeout=5) as sock:
            with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                cert = ssock.getpeercert()
                expiry_str = cert["notAfter"]
                expiry_date = datetime.datetime.strptime(expiry_str, "%b %d %H:%M:%S %Y %Z")
                days_remaining = (expiry_date - datetime.datetime.utcnow()).days
                status = "WARNING" if days_remaining <= WARNING_DAYS else "HEALTHY"
                return {
                    "host": hostname,
                    "days_remaining": days_remaining,
                    "expiry_date": expiry_date.strftime("%Y-%m-%d"),
                    "status": status
                }
    except Exception as exc:
        logging.error(f"Failed to check {hostname}: {exc}")
        return {"host": hostname, "status": "CRITICAL", "error": str(exc)}

if __name__ == "__main__":
    results = [check_ssl_expiry(ep["host"], ep["port"]) for ep in ENDPOINTS]
    print(json.dumps(results, indent=2))
