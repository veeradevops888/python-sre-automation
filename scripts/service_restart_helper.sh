#!/usr/bin/env bash
set -euo pipefail

SERVICE_NAME="${1:-}"

if [[ -z "${SERVICE_NAME}" ]]; then
  echo "Usage: $0 <service-name>"
  exit 1
fi

systemctl status "${SERVICE_NAME}" --no-pager || true
sudo systemctl restart "${SERVICE_NAME}"
systemctl status "${SERVICE_NAME}" --no-pager
