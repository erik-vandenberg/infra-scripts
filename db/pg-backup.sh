#!/bin/bash
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
DB_NAME=${1:-myapp}
pg_dump "$DB_NAME" | gzip > "/backups/${DB_NAME}_${TIMESTAMP}.sql.gz"
find /backups -name "*.sql.gz" -mtime +7 -delete
