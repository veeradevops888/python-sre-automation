#!/usr/bin/env bash
set -euo pipefail

NAMESPACE="${1:-default}"

echo "Checking pod health in namespace: ${NAMESPACE}"
kubectl get pods -n "${NAMESPACE}"

echo
echo "Pods not running:"
kubectl get pods -n "${NAMESPACE}" --field-selector=status.phase!=Running || true
