#!/bin/bash
# Remove untagged ECR images older than 30 days
REPO=$1
aws ecr describe-images --repository-name "$REPO" \
  --filter tagStatus=UNTAGGED \
  --query 'imageDetails[?imagePushedAt<`'$(date -d "-30 days" +%Y-%m-%d)'`].imageDigest' \
  --output text | while read digest; do
  aws ecr batch-delete-image --repository-name "$REPO" --image-ids imageDigest="$digest"
done
