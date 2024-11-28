#!/bin/bash
set -euo pipefail
# Deploy to staging K8s cluster
NAMESPACE=${1:-staging}
kubectl -n "$NAMESPACE" apply -f manifests/
kubectl -n "$NAMESPACE" rollout status deployment/webapp
echo "Deployed to $NAMESPACE"
