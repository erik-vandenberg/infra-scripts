#!/bin/bash
docker system prune -af --volumes
echo "Cleaned up $(docker system df | tail -1 | awk '{print $4}') of space"
