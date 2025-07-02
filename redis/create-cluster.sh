#!/bin/bash
set -euo pipefail
# Create a Redis cluster from 6 nodes
NODES=(
  "redis-1:6379"
  "redis-2:6379"
  "redis-3:6379"
  "redis-4:6379"
  "redis-5:6379"
  "redis-6:6379"
)

echo "Creating Redis cluster with ${#NODES[@]} nodes..."
redis-cli --cluster create "${NODES[@]}" \
  --cluster-replicas 1 \
  --cluster-yes

echo "Cluster status:"
redis-cli -h redis-1 cluster info
