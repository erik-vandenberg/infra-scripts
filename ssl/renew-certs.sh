#!/bin/bash
set -euo pipefail
# Renewed cert paths after migration to certbot v2
CERT_DIR="/etc/letsencrypt/live"
DOMAIN=${1:-"example.com"}

certbot renew \
  --cert-name "$DOMAIN" \
  --deploy-hook "systemctl reload nginx" \
  --post-hook "systemctl reload haproxy" \
  --quiet

# Verify cert expiry
EXPIRY=$(openssl x509 -enddate -noout -in "$CERT_DIR/$DOMAIN/fullchain.pem" | cut -d= -f2)
echo "Certificate for $DOMAIN valid until: $EXPIRY"
