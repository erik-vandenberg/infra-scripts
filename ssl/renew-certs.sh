#!/bin/bash
certbot renew --deploy-hook "systemctl reload nginx"
echo "Certificates renewed at $(date)"
