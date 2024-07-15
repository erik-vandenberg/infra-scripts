#!/bin/bash
# Remove terminating namespaces stuck in finalizer
NS=$1
kubectl get namespace "$NS" -o json | \
  jq '.spec.finalizers = []' | \
  kubectl replace --raw "/api/v1/namespaces/$NS/finalize" -f -
