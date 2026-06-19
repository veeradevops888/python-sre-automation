#!/usr/bin/env python3
import socket
import ssl
from datetime import datetime, timezone

HOSTS = ["github.com", "google.com"]

def get_ssl_expiry(hostname: str, port: int = 443) -> int:
    context = ssl.create_default_context()
    with socket.create_connection((hostname, port), timeout=5) as sock:
        with context.wrap_socket(sock, server_hostname=hostname) as secure_sock:
            cert = secure_sock.getpeercert()
            expiry = datetime.strptime(cert["notAfter"], "%b %d %H:%M:%S %Y %Z")
            expiry = expiry.replace(tzinfo=timezone.utc)
            return (expiry - datetime.now(timezone.utc)).days

if __name__ == "__main__":
    for host in HOSTS:
        try:
            days_left = get_ssl_expiry(host)
            status = "OK" if days_left > 30 else "WARNING"
            print(f"{host}: {days_left} days remaining [{status}]")
        except Exception as error:
            print(f"{host}: failed to check SSL expiry - {error}")
