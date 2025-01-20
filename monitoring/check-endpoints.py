#!/usr/bin/env python3
import requests
import sys
import json
from datetime import datetime

ENDPOINTS = [
    "https://www.nordviken-precision.eu",
    "https://support.nordviken-precision.eu",
]

results = []
for url in ENDPOINTS:
    try:
        r = requests.get(url, timeout=5, verify=True)
        results.append({"url": url, "status": r.status_code, "ok": r.ok})
    except Exception as e:
        results.append({"url": url, "status": "DOWN", "error": str(e)})

print(json.dumps({"timestamp": datetime.utcnow().isoformat(), "checks": results}, indent=2))
