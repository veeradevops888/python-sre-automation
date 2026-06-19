#!/usr/bin/env bash
set -euo pipefail

LOG_DIR="${1:-/var/log}"
RETENTION_DAYS="${2:-7}"

echo "Cleaning logs in ${LOG_DIR} older than ${RETENTION_DAYS} days"

find "${LOG_DIR}" -type f -name "*.log" -mtime +"${RETENTION_DAYS}" -print
# Remove echo below after validation:
# find "${LOG_DIR}" -type f -name "*.log" -mtime +"${RETENTION_DAYS}" -delete
